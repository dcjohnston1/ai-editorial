"""Is this episode live? Usage:
    python3 tools/check_live.py --date 2026-12-11 [--show <spotify show url or id>] [--feed <url or file>]

Prints one of three words for Spotify, on the first line: live, not live yet, could not tell.
Then checks our own feed: it holds the episode, and the audio address loads with the right size.
Exit code: 0 when the feed is good and Spotify says live, 1 when the feed is broken,
3 when the feed is good but Spotify is not live yet, 4 when Spotify could not be read.

No sign-in and no keys. Spotify side: the public embed page
https://open.spotify.com/embed/show/<id> carries the show's newest episode (title, release date,
duration) in its page data. Tested 2026-12-24 against four public shows: it matched the
newest item in the show's own feed for the two shows whose feeds were checked (The Daily, Huberman Lab).
It is not an official interface and can change. When the page cannot be read or does not look
like what we expect, the answer is "could not tell", never a guess.
"""
import argparse
import email.utils
import json
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from datetime import timezone
from pathlib import Path

ITUNES = "{http://www.itunes.com/dtds/podcast-1.0.dtd}"
UA = {"User-Agent": "Mozilla/5.0 (second-order feed check)"}
DEFAULT_SHOW = "2eKSNKxtdfc0ayxEOP4f0s"
DEFAULT_FEED = "https://dcjohnston1.github.io/ai-editorial/feed.xml"


def get(url, headers=None, method="GET", timeout=30):
    req = urllib.request.Request(url, headers={**UA, **(headers or {})}, method=method)
    return urllib.request.urlopen(req, timeout=timeout)


def show_id(s):
    m = re.search(r"show/([A-Za-z0-9]{22})", s) or re.fullmatch(r"([A-Za-z0-9]{22})", s)
    if not m:
        raise ValueError(f"not a Spotify show address or id: {s}")
    return m.group(1)


def read_feed(src):
    if re.match(r"https?://", src):
        data = get(src).read()
    else:
        data = Path(src).read_bytes()
    return ET.fromstring(data)


def find_item(feed, date):
    for it in feed.find("channel").findall("item"):
        enc = it.find("enclosure")
        if enc is not None and f"/audio/{date}-" in enc.get("url", ""):
            return it
    return None


def check_feed(feed, date, base_dir=None):
    """Return (ok, lines, item)."""
    out = []
    it = find_item(feed, date)
    if it is None:
        return False, [f"feed: no episode for {date}"], None
    enc = it.find("enclosure")
    title = it.findtext("title")
    out.append(f"feed: holds {date}, \"{title}\"")
    url, length = enc.get("url"), int(enc.get("length"))
    try:
        if base_dir and not re.match(r"https?://", url):
            raise RuntimeError("local feed")
        r = get(url, {"Range": "bytes=0-1023"})
        got = r.headers.get("Content-Range", "").split("/")[-1] or r.headers.get("Content-Length", "")
        head = r.read(3)
        if r.status not in (200, 206):
            return False, out + [f"audio: {url} answered {r.status}"], it
        if not (head[:3] == b"ID3" or head[:1] == b"\xff"):
            return False, out + [f"audio: {url} does not start like an MP3"], it
        if r.status == 200 and not got:
            got = str(length)
        if str(got) != str(length) and r.status == 206:
            return False, out + [f"audio: size at {url} is {got}, feed says {length}"], it
        out.append(f"audio: loads, {length} bytes, {'ranges ok' if r.status == 206 else 'no range support'}")
    except Exception as e:
        return False, out + [f"audio: {url} did not load ({e})"], it
    return True, out, it


def spotify_newest(sid):
    h = get(f"https://open.spotify.com/embed/show/{sid}").read().decode("utf-8", "replace")
    m = re.search(r'__NEXT_DATA__" type="application/json">(.*?)</script>', h, re.S)
    if not m:
        return None
    try:
        e = json.loads(m.group(1))["props"]["pageProps"]["state"]["data"]["entity"]
        if e.get("type") != "episode":
            return None
        return {"title": e["title"], "released": e["releaseDate"]["isoString"][:10],
                "seconds": round(e["duration"] / 1000)}
    except (KeyError, TypeError, ValueError):
        return None


def spotify_verdict(newest, item, date):
    if newest is None:
        return "could not tell", "Spotify's page could not be read or has a new shape"
    ours = item.findtext("title") if item is not None else None
    if newest["title"] == ours and newest["released"] == email.utils.parsedate_to_datetime(
            item.findtext("pubDate")).astimezone(timezone.utc).strftime("%Y-%m-%d"):
        return "live", f"Spotify's newest episode is \"{newest['title']}\" ({newest['released']}, {newest['seconds']} s)"
    if newest["released"] < date:
        return "not live yet", f"Spotify's newest episode is \"{newest['title']}\" ({newest['released']}), older than {date}"
    return "could not tell", (f"Spotify's newest episode is \"{newest['title']}\" ({newest['released']}). "
                              f"It is not the one we expect, and it is not older. A later or edited episode?")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--date", required=True)
    ap.add_argument("--show", default=DEFAULT_SHOW)
    ap.add_argument("--feed", default=DEFAULT_FEED, help="feed address or a local feed.xml")
    ap.add_argument("--no-spotify", action="store_true")
    a = ap.parse_args()
    try:
        feed = read_feed(a.feed)
    except Exception as e:
        print("could not tell" if not a.no_spotify else "feed broken")
        print(f"feed: could not be read ({e})")
        sys.exit(1)
    ok, lines, item = check_feed(feed, a.date, base_dir=None if re.match(r"https?://", a.feed) else a.feed)
    verdict, why = "could not tell", "Spotify not asked"
    if not a.no_spotify:
        try:
            verdict, why = spotify_verdict(spotify_newest(show_id(a.show)), item, a.date)
        except Exception as e:
            verdict, why = "could not tell", f"Spotify page did not load ({e})"
    print(verdict)
    print(f"spotify: {why}")
    for l in lines:
        print(l)
    if not ok:
        sys.exit(1)
    sys.exit({"live": 0, "not live yet": 3}.get(verdict, 4))


if __name__ == "__main__":
    main()
