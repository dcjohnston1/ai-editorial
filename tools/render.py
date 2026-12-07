"""Render episodes/<date>/script.md into episodes/<date>/episode.mp3.
Usage: python tools/render.py episodes/<date> [--dry-run]
Segments are cached in <episode>/.segments so a failed run can resume."""
import hashlib
import json
import pathlib
import re
import subprocess
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])

ROOT = pathlib.Path(__file__).resolve().parent.parent
CFG = json.loads((ROOT / "config" / "show.json").read_text())
MAX_CHARS = 2400


def parse(script):
    """Return a list of ("speech", voice, text) | ("sting", name) | ("pause", seconds)."""
    items, buf, buf_voice = [], [], None

    def flush():
        nonlocal buf, buf_voice
        if buf:
            items.append(("speech", buf_voice, " ".join(buf).strip()))
        buf, buf_voice = [], None

    for raw in script.splitlines():
        line = raw.strip()
        if line.startswith("#"):
            continue
        if not line:
            flush()
            continue
        m = re.fullmatch(r"\[\[sting(?::(\w+))?\]\]", line)
        if m:
            flush()
            items.append(("sting", m.group(1) or "default"))
            continue
        m = re.fullmatch(r"\[\[pause\s+([\d.]+)\]\]", line)
        if m:
            flush()
            items.append(("pause", float(m.group(1))))
            continue
        voice = "second" if line.startswith(">") else "main"
        text = line.lstrip("> ").strip() if voice == "second" else line
        if buf and voice != buf_voice:
            flush()
        buf_voice = voice
        buf.append(text)
    flush()
    # split long paragraphs on sentence boundaries
    out = []
    for it in items:
        if it[0] == "speech" and len(it[2]) > MAX_CHARS:
            chunk = ""
            for sent in re.split(r"(?<=[.!?])\s+", it[2]):
                if len(chunk) + len(sent) > MAX_CHARS and chunk:
                    out.append(("speech", it[1], chunk.strip()))
                    chunk = ""
                chunk += sent + " "
            if chunk.strip():
                out.append(("speech", it[1], chunk.strip()))
        else:
            out.append(it)
    return out


def to_wav(src, dst):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(src), "-ar", "44100", "-ac", "2",
                    str(dst)], check=True)


def silence(dst, secs):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i",
                    "anullsrc=r=44100:cl=stereo", "-t", str(secs), str(dst)], check=True)


def main():
    ep = pathlib.Path(sys.argv[1]).resolve()
    dry = "--dry-run" in sys.argv
    items = parse((ep / "script.md").read_text())
    speech = [i for i in items if i[0] == "speech"]
    words = sum(len(i[2].split()) for i in speech)
    print(f"{len(items)} items, {len(speech)} speech segments, {words} words, "
          f"about {words / 150:.1f} min")
    if dry:
        for i in items:
            print(i[0], i[1] if i[0] != "speech" else f"{i[1]}: {i[2][:70]}")
        return

    from eleven import tts

    seg_dir = ep / ".segments"
    seg_dir.mkdir(exist_ok=True)
    gap = seg_dir / "gap.wav"
    silence(gap, CFG["paragraph_gap_seconds"])
    wavs = []
    for n, it in enumerate(items):
        if it[0] == "sting":
            path = ROOT / CFG["stings"].get(it[1], CFG["stings"]["default"])
            if not path.exists():
                sys.exit(f"missing sting {path}; run tools/stings.py")
            w = seg_dir / f"{n:04d}_sting.wav"
            to_wav(path, w)
            wavs += [w, gap]
        elif it[0] == "pause":
            w = seg_dir / f"{n:04d}_pause.wav"
            silence(w, it[1])
            wavs.append(w)
        else:
            _, voice_key, text = it
            voice = CFG["voices"][voice_key]
            h = hashlib.sha1(f"{voice}{CFG['tts_model']}{text}".encode()).hexdigest()[:12]
            mp3 = seg_dir / f"{n:04d}_{voice_key}_{h}.mp3"
            if not mp3.exists():
                prev = next((x[2] for x in reversed(items[:n]) if x[0] == "speech"), None)
                nxt = next((x[2] for x in items[n + 1:] if x[0] == "speech"), None)
                mp3.write_bytes(tts(text, voice, CFG["tts_model"], CFG["output_format"], prev, nxt))
                print(f"tts {n}/{len(items)}")
            w = mp3.with_suffix(".wav")
            to_wav(mp3, w)
            wavs += [w, gap]
    lst = seg_dir / "concat.txt"
    lst.write_text("".join(f"file '{w}'\n" for w in wavs))
    out = ep / "episode.mp3"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst),
                    "-af", f"loudnorm=I={CFG['loudness_lufs']}:TP=-1.5:LRA=11",
                    "-ar", "44100", "-b:a", "128k", str(out)], check=True)
    dur = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of",
                          "csv=p=0", str(out)], capture_output=True, text=True).stdout.strip()
    print(f"wrote {out} ({float(dur) / 60:.1f} min)")


if __name__ == "__main__":
    main()
