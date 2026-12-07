"""Print this week's ElevenLabs character budget. Usage: python tools/budget.py
Budget = (limit - used - reserve) / Fridays left before the quota resets, capped at CAP.
Spoken English runs about 6 characters per word and 150 words per minute."""
import datetime
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
import requests  # noqa: E402
from eleven import BASE, HEADERS  # noqa: E402

RESERVE, CAP = 800, 6000
j = requests.get(BASE + "/v1/user/subscription", headers=HEADERS, timeout=60).json()
left = j["character_limit"] - j["character_count"] - RESERVE
reset = datetime.date.fromtimestamp(j["next_character_count_reset_unix"])
today = datetime.date.today()
fridays = sum(1 for d in range((reset - today).days)
              if (today + datetime.timedelta(d)).weekday() == 4) or 1
budget = max(0, min(CAP, left // fridays))
print(f"tier={j['tier']} left={left} reset={reset} fridays_before_reset={fridays}")
print(f"BUDGET {budget} characters, about {budget // 6} words, about {budget / 6 / 150:.1f} min")
