"""Flag banned AI-writing patterns in a script. Usage: python tools/lint_script.py <script.md>
Exit code 1 if anything is found. Rules mirror CLAUDE.md; keep them in sync."""
import re
import sys

RULES = [
    (r"—|–| -- ", "dash: use a period or comma"),
    (r"\b(it'?s|this is|that'?s)\s+not\s+(just\s+|about\s+|only\s+)?[^.?!]{1,60}[,;:]\s*(it'?s|but)\b",
     "the not-X-but-Y turn"),
    (r"\bless\s+\w+\s+than\s+\w+", "possible not-X-but-Y turn (less X than Y)"),
    (r"\bisn'?t about\b", "the not-X-but-Y turn"),
    (r"\b(will|does|do|did|is|are|was|were|can)(n'?t| not) [^.?!]{1,60}\.\s+(It|They|This|That) "
     r"(makes?|is|are|does|do|was|were)\b", "the not-X-but-Y turn across two sentences"),
    (r",\s+not\s+[\w'-]+(\s+[\w'-]+)?[.!]", "the X-not-Y cousin of the not-X-but-Y turn"),
    (r"\b(delve|tapestry|landscape|navigate|navigating|crucial|pivotal|robust|moreover|furthermore|"
     r"game[- ]changer|unprecedented|seamless|leverage|realm|testament)\b", "filler word"),
    (r"\b(let'?s dive in|here'?s the thing|in a world where|in conclusion|only time will tell|"
     r"remains to be seen|at the end of the day|buckle up)\b", "throat clearing or shrug"),
    (r"\b(may|might|could) (potentially|possibly|arguably)\b", "hedging stack"),
    (r"\bmy (claim|thesis|ruling|verdict)\b|\bhere is my\b|\bI rule\b",
     "announcing the scaffolding: state the position, do not label it"),
    (r"^[^#>\[].{0,80}\?$", "rhetorical question as a line; check it"),
]


def main():
    path = sys.argv[1]
    hits = 0
    pauses = 0
    for n, line in enumerate(open(path, encoding="utf-8"), 1):
        if line.startswith("#"):
            continue
        pauses += len(re.findall(r"\[\[pause\b", line))
        for pat, why in RULES:
            for m in re.finditer(pat, line, flags=re.I):
                hits += 1
                print(f"{path}:{n}: {why}: '{m.group(0)[:60]}'")
    print(f"{pauses} pause mark(s)")
    print(f"{hits} hit(s)")
    sys.exit(1 if hits else 0)


if __name__ == "__main__":
    main()
