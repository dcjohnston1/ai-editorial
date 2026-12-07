"""Generate the section stings once. Usage: python tools/stings.py [--force]
Edit PROMPTS to change the sound of the show; keep it stable week to week."""
import pathlib
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from eleven import sound  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
PROMPTS = {
    "open": ("A short warm analog synth phrase, two rising notes over a soft felt piano chord, "
             "calm and curious, clean ending", 4.0),
    "section": ("A single soft felt piano note with a gentle analog synth swell underneath, "
                "brief and clean, a quiet page turn", 2.0),
    "close": ("A short warm felt piano and analog synth phrase resolving downward, gentle and "
              "final, clean ending", 4.0),
}

force = "--force" in sys.argv
for name, (prompt, secs) in PROMPTS.items():
    out = ROOT / "assets" / "stings" / f"{name}.mp3"
    if out.exists() and not force:
        print("exists", out)
        continue
    out.write_bytes(sound(prompt, secs))
    print("wrote", out)
