"""Build the podcast site: feed.xml, audio, show cover and a one-page index.html.

Usage:
    python3 tools/feed.py [--out _site] [--ready-for-switch]
    python3 tools/feed.py --add-existing YYYY-MM-DD --title T --published 2026-12-07T16:44:00Z [--guid ID]

Reads episodes/<YYYY-MM-DD>/ (episode.mp3 and episode.json), show/feed.json and
show/existing-episodes.json. Writes <out>/feed.xml, <out>/audio/, <out>/cover-<hash>.jpg,
<out>/index.html and <out>/.nojekyll.

Rules (see ARCHITECTURE.md, "Feed"):
- Same input, same output. Nothing in the output depends on the clock or the machine.
- A broken or half-finished episode folder stops the build (exit 2) with a plain message,
  so the last good feed stays up.
- Folders named test-* and folders before 2026-12-07 are skipped. Everything else
  that is named YYYY-MM-DD is an episode and must be complete.
- Publishing at our own address changes nothing on Spotify, so a stand-in id does not stop it.
  Only a broken episode does.
- --ready-for-switch (alias --final) is the separate check run before anyone touches Spotify's
  "Redirect". It fails while show/feed.json lists a stand-in, an episode id still starts with
  STANDIN, or show/existing-episodes.json does not say all_episodes_listed is true.
- --add-existing adds an episode already on the live show to show/existing-episodes.json.
- The audio address is audio/<date>-<first 8 hex of the file's sha256>.mp3. If the audio is
  ever replaced, its address changes. Spotify only re-downloads a file whose address changes.
- FEED_EMAIL (environment, optional): written as itunes:owner only when set. It is never
  printed. Leave it empty unless Spotify asks for a claim code.
"""
import argparse
import datetime
import email.utils
import hashlib
import html
import json
import os
import re
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FIRST_EPISODE = "2026-12-07"
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
NS = {
    "itunes": "http://www.itunes.com/dtds/podcast-1.0.dtd",
    "content": "http://purl.org/rss/1.0/modules/content/",
}
COVER_PX = 3000


class BuildError(Exception):
    pass


def load_json(path):
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise BuildError(f"missing file: {Path(path).relative_to(ROOT)}")
    except json.JSONDecodeError as e:
        raise BuildError(f"{Path(path).relative_to(ROOT)} is not valid JSON: {e}")


def parse_time(text, where):
    try:
        t = datetime.datetime.strptime(text, "%Y-%m-%dT%H:%M:%SZ")
    except (TypeError, ValueError):
        raise BuildError(f"{where}: 'published' must look like 2026-12-11T12:00:00Z, got {text!r}")
    return t.replace(tzinfo=datetime.timezone.utc)


def sha8(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()[:8]


def mp3_info(path):
    """Seconds (float) and codec from the real file. Fails on a file that is not MP3 audio."""
    try:
        out = subprocess.run(
            ["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries",
             "stream=codec_name:format=duration", "-of", "json", str(path)],
            capture_output=True, text=True, check=True).stdout
    except FileNotFoundError:
        raise BuildError("ffprobe is not installed (it comes with ffmpeg)")
    except subprocess.CalledProcessError as e:
        raise BuildError(f"{path.relative_to(ROOT)} is not readable audio: {e.stderr.strip()[:200]}")
    j = json.loads(out)
    streams = j.get("streams") or []
    if not streams or streams[0].get("codec_name") != "mp3":
        raise BuildError(f"{path.relative_to(ROOT)} is not an MP3 file")
    try:
        seconds = float(j["format"]["duration"])
    except (KeyError, ValueError):
        raise BuildError(f"{path.relative_to(ROOT)} has no readable duration")
    # The header can claim more than the file holds. Decode it all and trust the decoded length.
    dec = subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-i", str(path), "-f", "null", "-"],
                         capture_output=True, text=True)
    if dec.returncode != 0 or dec.stderr.strip():
        raise BuildError(f"{path.relative_to(ROOT)} has damaged audio: {dec.stderr.strip()[:200]}")
    t = subprocess.run(["ffmpeg", "-nostdin", "-i", str(path), "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    m = re.findall(r"time=(\d+):(\d+):(\d+\.\d+)", t)
    if not m:
        raise BuildError(f"{path.relative_to(ROOT)} could not be decoded")
    h, mi, sec = m[-1]
    decoded = int(h) * 3600 + int(mi) * 60 + float(sec)
    if abs(decoded - seconds) > 2:
        raise BuildError(f"{path.relative_to(ROOT)} is cut short: header says {seconds:.0f} s, audio holds {decoded:.0f} s")
    seconds = decoded
    if seconds < 30:
        raise BuildError(f"{path.relative_to(ROOT)} is only {seconds:.0f} seconds long. Half-finished?")
    return seconds


def episode_dirs():
    eps = ROOT / "episodes"
    found = []
    for d in sorted(eps.iterdir()):
        if not d.is_dir() or d.name.startswith("test-") or not DATE_RE.match(d.name):
            continue
        if d.name < FIRST_EPISODE:
            continue
        found.append(d)
    return found


def read_episode(d, registry, site):
    rel = d.relative_to(ROOT)
    for need in ("episode.mp3", "episode.json"):
        if not (d / need).is_file():
            raise BuildError(f"{rel} is missing {need}. Finish the episode folder or move it out of episodes/.")
    meta = load_json(d / "episode.json")
    title = (meta.get("title") or "").strip()
    desc = (meta.get("description") or "").strip()
    if not title:
        raise BuildError(f"{rel}/episode.json has no title")
    if len(desc) < 40:
        raise BuildError(f"{rel}/episode.json needs a listener-ready description (two or three sentences)")
    reg = registry.get(d.name)
    published = meta.get("published") or (reg or {}).get("published")
    pub = parse_time(published, f"{rel}/episode.json")
    guid = (reg or {}).get("guid") or f"second-order-{d.name}"
    if reg and reg.get("title") and reg["title"] != title:
        raise BuildError(f"{rel}/episode.json title {title!r} differs from the title already on Spotify "
                         f"({reg['title']!r}). Titles of live episodes must not change.")
    if reg and reg.get("published") and reg["published"] != published:
        raise BuildError(f"{rel}/episode.json 'published' differs from the date already on Spotify "
                         f"({reg['published']}). It must not change.")
    links = meta.get("links") or []
    for ln in links:
        if not (isinstance(ln, dict) and str(ln.get("url", "")).startswith("https://") and ln.get("title")):
            raise BuildError(f"{rel}/episode.json: every link needs a title and an https url")
    mp3 = d / "episode.mp3"
    seconds = mp3_info(mp3)
    name = f"audio/{d.name}-{sha8(mp3)}.mp3"
    return {
        "date": d.name, "title": title, "description": desc, "pub": pub, "guid": guid,
        "mp3": mp3, "audio_path": name, "audio_url": f"{site}/{name}",
        "bytes": mp3.stat().st_size, "seconds": int(round(seconds)), "links": links,
    }


def make_cover(src, out_dir):
    from PIL import Image
    if not src.is_file():
        raise BuildError(f"missing show cover: {src.relative_to(ROOT)}")
    im = Image.open(src)
    if im.width != im.height:
        raise BuildError(f"show cover must be square, it is {im.width} x {im.height}")
    if im.width < 1400:
        raise BuildError(f"show cover is {im.width} px wide. Use at least 1400.")
    im = im.convert("RGB")
    if im.width != COVER_PX:
        im = im.resize((COVER_PX, COVER_PX), Image.LANCZOS)
    tmp = out_dir / "cover.tmp.jpg"
    im.save(tmp, "JPEG", quality=88, optimize=True, progressive=False, subsampling=0)
    name = f"cover-{sha8(tmp)}.jpg"
    tmp.rename(out_dir / name)
    return name


def build_feed(show, episodes, cover_url, site, owner_email):
    ET.register_namespace("itunes", NS["itunes"])
    ET.register_namespace("content", NS["content"])
    rss = ET.Element("rss", {"version": "2.0"})
    ch = ET.SubElement(rss, "channel")

    def add(parent, tag, text=None, **attrs):
        if ":" in tag:
            p, t = tag.split(":")
            tag = "{%s}%s" % (NS[p], t)
        e = ET.SubElement(parent, tag, attrs)
        if text is not None:
            e.text = text
        return e

    add(ch, "title", show["title"])
    add(ch, "link", site + "/")
    add(ch, "description", show["description"])
    add(ch, "language", show["language"])
    img = add(ch, "image")
    add(img, "url", cover_url)
    add(img, "title", show["title"])
    add(img, "link", site + "/")
    add(ch, "itunes:author", show["author"])
    add(ch, "itunes:image", href=cover_url)
    add(ch, "itunes:explicit", show["explicit"])
    add(ch, "itunes:type", "episodic")
    add(ch, "itunes:category").set("text", show["category"])
    if owner_email:
        owner = add(ch, "itunes:owner")
        add(owner, "itunes:name", show["title"])
        add(owner, "itunes:email", owner_email)
    if episodes:
        add(ch, "lastBuildDate", email.utils.format_datetime(max(e["pub"] for e in episodes)))
    for e in sorted(episodes, key=lambda e: e["pub"], reverse=True):
        it = add(ch, "item")
        add(it, "title", e["title"])
        add(it, "description", e["description"])
        if e["links"]:
            body = "<p>" + html.escape(e["description"]) + "</p><p>Sources:</p><ul>" + "".join(
                f'<li><a href="{html.escape(l["url"], quote=True)}">{html.escape(l["title"])}</a></li>'
                for l in e["links"]) + "</ul>"
            add(it, "content:encoded", body)
        add(it, "guid", e["guid"], isPermaLink="false")
        add(it, "pubDate", email.utils.format_datetime(e["pub"]))
        add(it, "enclosure", url=e["audio_url"], length=str(e["bytes"]), type="audio/mpeg")
        add(it, "itunes:duration", str(e["seconds"]))
        add(it, "itunes:explicit", show["explicit"])
        add(it, "itunes:episodeType", "full")
    ET.indent(rss, space="  ")
    return ET.tostring(rss, encoding="utf-8", xml_declaration=True)


def validate(feed_bytes, episodes, out_dir):
    """Check the written feed against the delivery spec, tag by tag. Raises BuildError."""
    problems = []
    root = ET.fromstring(feed_bytes)
    if root.tag != "rss" or root.get("version") != "2.0":
        problems.append("root must be <rss version=2.0>")
    chans = root.findall("channel")
    if len(chans) != 1:
        problems.append("exactly one <channel> is required")
        raise BuildError("feed check failed: " + "; ".join(problems))
    ch = chans[0]
    one = lambda parent, path: parent.findall(path, NS)

    for tag in ("title", "link", "description", "itunes:author"):
        n = one(ch, tag)
        if len(n) != 1 or not (n[0].text or "").strip():
            problems.append(f"channel needs exactly one non-empty <{tag}>")
    for tag in ("language",):
        if len(one(ch, tag)) > 1:
            problems.append(f"channel has more than one <{tag}>")
    if not one(ch, "itunes:image") and not one(ch, "image"):
        problems.append("channel needs itunes:image or image")
    for im in one(ch, "itunes:image"):
        cover = out_dir / im.get("href", "").rsplit("/", 1)[-1]
        if not cover.is_file():
            problems.append("itunes:image points to a file that is not in the site")
    cats = one(ch, "itunes:category")
    if not cats or not all(c.get("text") for c in cats):
        problems.append("channel should carry an itunes:category with a text attribute (Spotify recommends from it)")
    for tag in ("explicit",):
        v = [e.text for e in one(ch, "itunes:" + tag)]
        if v and v[0] not in ("yes", "true", "no", "false", "clean"):
            problems.append(f"itunes:{tag} must be yes, true, no, false or clean")
    t = one(ch, "itunes:type")
    if t and t[0].text not in ("episodic", "serial"):
        problems.append("itunes:type must be episodic or serial")
    items = ch.findall("item")
    if not items:
        problems.append("a feed needs at least one <item>")
    seen = set()
    last = None
    for n, it in enumerate(items, 1):
        where = f"item {n}"
        g = it.findall("guid")
        if len(g) != 1 or not (g[0].text or "").strip():
            problems.append(f"{where}: exactly one non-empty <guid>")
        elif g[0].text in seen:
            problems.append(f"{where}: guid {g[0].text} is used twice")
        else:
            seen.add(g[0].text)
        pd = it.findall("pubDate")
        if len(pd) != 1:
            problems.append(f"{where}: exactly one <pubDate>")
        else:
            try:
                d = email.utils.parsedate_to_datetime(pd[0].text)
                if last and d > last:
                    problems.append(f"{where}: items must be newest first")
                last = d
            except (TypeError, ValueError):
                problems.append(f"{where}: pubDate is not RFC 2822")
        title = it.findall("title") + it.findall("{http://search.yahoo.com/mrss/}title")
        if len(title) != 1:
            problems.append(f"{where}: exactly one of title or media:title, never both")
        desc = it.findall("description") + it.findall("{http://search.yahoo.com/mrss/}description")
        if len(desc) != 1:
            problems.append(f"{where}: exactly one of description or media:description, never both")
        enc = it.findall("enclosure")
        if len(enc) != 1:
            problems.append(f"{where}: exactly one <enclosure>")
        else:
            e = enc[0]
            if not (e.get("url") or "").startswith(("https://", "http://localhost")) or e.get("type") != "audio/mpeg":
                problems.append(f"{where}: enclosure needs an https url and type audio/mpeg")
            f = out_dir / "audio" / (e.get("url") or "").rsplit("/", 1)[-1]
            if not f.is_file():
                problems.append(f"{where}: enclosure file is not in the site")
            elif str(f.stat().st_size) != e.get("length"):
                problems.append(f"{where}: enclosure length does not match the file")
        du = it.findall("itunes:duration", NS)
        if du and not re.fullmatch(r"\d+|\d{1,2}:\d{2}|\d{1,2}:\d{2}:\d{2}", du[0].text or ""):
            problems.append(f"{where}: itunes:duration format")
        for tag in ("explicit",):
            v = [x.text for x in it.findall("itunes:" + tag, NS)]
            if v and v[0] not in ("yes", "true", "no", "false", "clean"):
                problems.append(f"{where}: itunes:explicit value")
        et = it.findall("itunes:episodeType", NS)
        if et and et[0].text not in ("full", "trailer", "bonus"):
            problems.append(f"{where}: itunes:episodeType must be full, trailer or bonus")
    if problems:
        raise BuildError("feed check failed:\n  - " + "\n  - ".join(problems))
    return len(items)


def index_html(show, episodes, cover_name):
    rows = []
    for e in sorted(episodes, key=lambda e: e["pub"], reverse=True):
        src = "".join(
            f'<li><a href="{html.escape(l["url"], quote=True)}">{html.escape(l["title"])}</a></li>' for l in e["links"])
        rows.append(
            f'<article><h2>{html.escape(e["title"])}</h2>'
            f'<p class="d">{e["pub"].strftime("%B %-d, %Y")}</p>'
            f'<p>{html.escape(e["description"])}</p>'
            f'<audio controls preload="none" src="{html.escape(e["audio_path"])}"></audio>'
            + (f"<details><summary>Sources</summary><ul>{src}</ul></details>" if src else "") + "</article>")
    return f"""<!doctype html>
<html lang="{html.escape(show['language'])}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(show['title'])}</title>
<link rel="alternate" type="application/rss+xml" title="{html.escape(show['title'])}" href="feed.xml">
<style>body{{font:17px/1.5 Georgia,serif;max-width:40rem;margin:2rem auto;padding:0 1rem;color:#1b1a17}}
img{{width:12rem;border-radius:6px}}audio{{width:100%}}.d{{color:#666;margin:0}}article{{margin:2rem 0}}</style></head>
<body><img src="{cover_name}" alt="{html.escape(show['title'])} cover art">
<h1>{html.escape(show['title'])}</h1><p>{html.escape(show['description'])}</p>
<p><a href="feed.xml">Podcast feed (RSS)</a> · <a href="https://github.com/dcjohnston1/ai-editorial">Scripts, sources and rules</a></p>
{''.join(rows)}</body></html>
"""


def build(out, final=False, quiet=False):
    show = load_json(ROOT / "show" / "feed.json")
    registry = {k: v for k, v in load_json(ROOT / "show" / "existing-episodes.json").items() if DATE_RE.match(k)}
    site = (os.environ.get("SITE_URL") or show["site_url"]).rstrip("/")
    if not site.startswith("https://"):
        if site.startswith("http://localhost") or site.startswith("http://127."):
            pass
        else:
            raise BuildError("SITE_URL must be https (Spotify needs it)")
    standins = sorted(show.get("standins") or {})
    if final:
        left = standins + [f"guid:{k}" for k, v in registry.items() if str(v.get("guid", "")).startswith("STANDIN")]
        if load_json(ROOT / "show" / "existing-episodes.json").get("all_episodes_listed") is not True:
            left.append("all_episodes_listed (nobody has confirmed the live show has no other episode)")
        left = sorted(set(left))
        if left:
            raise BuildError("NOT READY FOR THE SPOTIFY SWITCH. Still open: "
                             + ", ".join(left) + ". See show/feed.json and show/existing-episodes.json.")
    dirs = episode_dirs()
    if not dirs:
        raise BuildError("no episode folders found under episodes/")
    episodes = [read_episode(d, registry, site) for d in dirs]
    missing = [k for k in registry if k not in {e["date"] for e in episodes}]
    if missing:
        raise BuildError(f"episodes already on the show are missing from episodes/: {', '.join(missing)}. "
                         "Removing one would remove it from Spotify.")
    if out.exists():
        shutil.rmtree(out)
    (out / "audio").mkdir(parents=True)
    cover = make_cover(ROOT / show["cover"], out)
    for e in episodes:
        shutil.copyfile(e["mp3"], out / e["audio_path"])
    email_addr = os.environ.get("FEED_EMAIL", "").strip()
    if email_addr and not re.fullmatch(r"[^@\s<>&\"]+@[^@\s<>&\"]+\.[^@\s<>&\"]+", email_addr):
        raise BuildError("FEED_EMAIL is set but is not an email address (value not shown)")
    feed = build_feed(show, episodes, f"{site}/{cover}", site, email_addr)
    (out / "feed.xml").write_bytes(feed)
    n = validate(feed, episodes, out)
    (out / "index.html").write_text(index_html(show, episodes, cover), encoding="utf-8")
    (out / ".nojekyll").write_text("")
    if not quiet:
        print(f"feed ok: {n} episodes, address {site}/feed.xml")
        print(f"cover: {cover} ({(out / cover).stat().st_size // 1024} KB)")
        print(f"owner email in feed: {'yes' if email_addr else 'no'}")
        print(f"stand-ins left: {', '.join(standins) or 'none'}" + ("" if final or not standins else "  (publishing is fine; the switch check will fail)"))
    return out


def add_existing(a):
    if not DATE_RE.match(a.add_existing) or not a.title or not a.published:
        raise BuildError("--add-existing needs DATE (YYYY-MM-DD), --title and --published (2026-12-07T16:44:00Z)")
    parse_time(a.published, "--published")
    p = ROOT / "show" / "existing-episodes.json"
    reg = load_json(p)
    if a.add_existing in reg:
        raise BuildError(f"{a.add_existing} is already listed. Edit {p.relative_to(ROOT)} by hand to change it.")
    reg[a.add_existing] = {"guid": a.guid or f"STANDIN-id-from-spotify-feed-{a.add_existing}",
                           "title": a.title, "published": a.published}
    p.write_text(json.dumps(reg, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"added {a.add_existing}. The build now needs episodes/{a.add_existing}/ with the same title and date.")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(ROOT / "_site"))
    ap.add_argument("--ready-for-switch", "--final", dest="final", action="store_true",
                    help="fail while any stand-in id is left or the live show may hold an unlisted episode")
    ap.add_argument("--add-existing", metavar="DATE", help="add an episode already on the live show, then exit")
    ap.add_argument("--title")
    ap.add_argument("--published")
    ap.add_argument("--guid", help="Spotify's own id; omit while unknown")
    a = ap.parse_args()
    try:
        if a.add_existing:
            return add_existing(a)
        build(Path(a.out), a.final)
    except BuildError as e:
        print(f"BUILD STOPPED: {e}", file=sys.stderr)
        sys.exit(2)


if __name__ == "__main__":
    main()
