"""Minimal ElevenLabs HTTP client. The cloud proxy injects the real key for api.elevenlabs.io;
locally, set ELEVENLABS_API_KEY."""
import os
import time

import requests

BASE = "https://api.elevenlabs.io"
HEADERS = {"xi-api-key": os.environ.get("ELEVENLABS_API_KEY", "injected-by-proxy")}


def _post(path, params=None, json=None):
    for attempt in range(4):
        r = requests.post(BASE + path, params=params, json=json, headers=HEADERS, timeout=180)
        if r.status_code in (429, 500, 502, 503) and attempt < 3:
            time.sleep(2 ** attempt * 3)
            continue
        r.raise_for_status()
        return r.content
    raise RuntimeError("unreachable")


def list_voices():
    r = requests.get(BASE + "/v1/voices", headers=HEADERS, timeout=60)
    r.raise_for_status()
    return r.json()["voices"]


def tts(text, voice, model, output_format, previous_text=None, next_text=None):
    body = {
        "text": text,
        "model_id": model,
        "voice_settings": {
            "stability": voice.get("stability", 0.5),
            "similarity_boost": voice.get("similarity_boost", 0.8),
            "style": voice.get("style", 0.0),
            "use_speaker_boost": True,
        },
    }
    if previous_text:
        body["previous_text"] = previous_text[-1000:]
    if next_text:
        body["next_text"] = next_text[:1000]
    return _post(f"/v1/text-to-speech/{voice['voice_id']}", {"output_format": output_format}, body)


def sound(prompt, seconds):
    return _post("/v1/sound-generation", json={"text": prompt, "duration_seconds": seconds,
                                                "prompt_influence": 0.5})
