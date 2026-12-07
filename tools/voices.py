"""List available ElevenLabs voices to choose the show's voices. Usage: python tools/voices.py"""
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from eleven import list_voices  # noqa: E402

for v in list_voices():
    labels = ", ".join(f"{k}={val}" for k, val in (v.get("labels") or {}).items())
    print(f"{v['voice_id']}  {v['name']:<24} {labels}")
    if v.get("preview_url"):
        print(f"    preview: {v['preview_url']}")
