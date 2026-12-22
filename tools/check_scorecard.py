"""Validate evaluation/scorecard.csv. Usage: python3 tools/check_scorecard.py [path]
Exit 1 and list problems if columns or values are invalid. Runs before every scorecard commit."""
import csv, re, sys

COLS = ["date", "type", "final_review_score", "rounds_used", "gaps_large", "gaps_medium", "gaps_small",
        "rubric_version", "outside_score", "outside_vs_last_week", "outside_vs_reference", "outside_status"]
CMP = {"", "better", "worse", "same"}


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "evaluation/scorecard.csv"
    rows = list(csv.reader(open(path, encoding="utf-8")))
    bad = []
    if not rows or rows[0] != COLS:
        print("header must be:", ",".join(COLS)); return 1
    seen = set()
    for n, r in enumerate(rows[1:], 2):
        if len(r) != len(COLS):
            bad.append(f"line {n}: {len(r)} columns, need {len(COLS)}"); continue
        d = dict(zip(COLS, r))
        def need(ok, msg):
            if not ok: bad.append(f"line {n}: {msg}")
        need(re.fullmatch(r"\d{4}-\d{2}-\d{2}", d["date"]) is not None, "date must be YYYY-MM-DD")
        need(d["type"] in ("practice", "episode"), "type must be practice or episode")
        key = (d["date"], d["type"])
        need(key not in seen, "duplicate date and type"); seen.add(key)
        for c, lo, hi in [("final_review_score", 1, 10), ("rounds_used", 1, 3), ("gaps_large", 0, 99),
                          ("gaps_medium", 0, 99), ("gaps_small", 0, 99), ("outside_score", 1, 10)]:
            need(d[c] == "" or (d[c].isdigit() and lo <= int(d[c]) <= hi), f"{c} must be blank or a whole number {lo}-{hi}")
        for c in ("outside_vs_last_week", "outside_vs_reference"):
            need(d[c] in CMP, f"{c} must be blank, better, worse or same")
        need(d["outside_status"] in ("", "graded", "not graded"), "outside_status must be blank, graded or not graded")
        if d["type"] == "practice":
            need(not any(d[c] for c in COLS[4:7] + COLS[7:]), "practice rows leave gaps and outside columns blank")
        if d["outside_score"]:
            need(d["rubric_version"] != "" and d["outside_status"] == "graded", "a graded row needs rubric_version and status graded")
        if d["outside_status"] == "not graded":
            need(not d["outside_score"], "not graded rows must have no outside score")
    for b in bad: print(b)
    print("scorecard OK" if not bad else f"{len(bad)} problem(s)")
    return 1 if bad else 0


sys.exit(main())
