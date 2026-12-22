"""Outside grader helper. Usage:
  python3 tools/outside_grade.py prepare --date YYYY-MM-DD --this <script> [--last <script>] --reference <script>
      Builds the blind prompt (evaluation/outside/<date>-prompt.txt) and the shuffle key
      (evaluation/outside/<date>-key.json). If last and the reference are the same file, send two scripts.
  python3 tools/outside_grade.py record --date YYYY-MM-DD --answer <file>
      Reads the grader's reply, maps letters back with the key, saves evaluation/outside/<date>-answer.txt
      and prints the this-week score and comparisons. Prints NOT GRADED if the reply is not in the form.
Rubric lives in tools/prompts/outside_grader.md (frozen; version in RUBRIC_VERSION)."""
import argparse, json, os, random, re, sys

RUBRIC_VERSION = "1"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "evaluation", "outside")


def clean(path):
    """Spoken text only: no comment lines, no ident line, no [[tags]]."""
    keep = []
    for line in open(path, encoding="utf-8"):
        s = line.rstrip("\n")
        if s.startswith("#") or re.search(r"This is Second Order\.", s):
            continue
        s = re.sub(r"\[\[[^\]]*\]\]", "", s)
        if s.startswith("> "):
            s = s[2:]
        keep.append(s)
    return re.sub(r"\n{3,}", "\n\n", "\n".join(keep)).strip()


def prompt_body():
    t = open(os.path.join(ROOT, "tools", "prompts", "outside_grader.md"), encoding="utf-8").read()
    return t.split("---- BEGIN PROMPT (everything below is sent) ----", 1)[1].strip()


def prepare(a):
    # One script per distinct file. A file can hold several roles (this, last, reference).
    files = {}
    for role, f in [("this", a.this), ("last", a.last), ("reference", a.reference)]:
        if f:
            files.setdefault(os.path.abspath(f), (f, []))[1].append(role)
    roles = [(rs, f) for f, rs in files.values()]
    random.SystemRandom().shuffle(roles)
    letters = "ABC"[: len(roles)]
    key = {letters[i]: {"roles": r, "file": f} for i, (r, f) in enumerate(roles)}
    scripts = "\n\n".join(f"===== SCRIPT {letters[i]} =====\n{clean(f)}" for i, (r, f) in enumerate(roles))
    p = (prompt_body().replace("{N}", str(len(roles))).replace("{LABELS}", ", ".join(letters))
         .replace("{SCORE_FORM}", ", ".join(f"{l}=<1-10>" for l in letters))
         .replace("{LABEL_LINES}", "\n".join(f"{l}: <reason>" for l in letters))
         .replace("{SCRIPTS}", scripts))
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, f"{a.date}-prompt.txt"), "w", encoding="utf-8").write(p)
    json.dump({"rubric_version": RUBRIC_VERSION, "key": key}, open(os.path.join(OUT, f"{a.date}-key.json"), "w"), indent=1)
    print(f"wrote prompt and key for {a.date}: {len(roles)} scripts")


def record(a):
    text = open(a.answer, encoding="utf-8").read()
    key = json.load(open(os.path.join(OUT, f"{a.date}-key.json")))["key"]
    m = re.search(r"SCORES:\s*(.+)", text)
    scores = dict(re.findall(r"([ABC])\s*=\s*(\d+)", m.group(1))) if m else {}
    if set(scores) != set(key) or any(not 1 <= int(v) <= 10 for v in scores.values()):
        print("NOT GRADED (reply not in the required form)")
        return 1
    by_role = {role: int(scores[l]) for l in key for role in key[l]["roles"]}
    open(os.path.join(OUT, f"{a.date}-answer.txt"), "w", encoding="utf-8").write(text)
    cmp = lambda x, y: "better" if x > y else "worse" if x < y else "same"
    print("scores by role:", by_role)
    print("outside_score:", by_role["this"])
    if "last" in by_role:
        print("outside_vs_last_week:", cmp(by_role["this"], by_role["last"]))
    print("outside_vs_reference:", cmp(by_role["this"], by_role["reference"]))
    return 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    sp = ap.add_subparsers(dest="cmd", required=True)
    p = sp.add_parser("prepare"); p.add_argument("--date", required=True); p.add_argument("--this", required=True)
    p.add_argument("--last"); p.add_argument("--reference", required=True)
    r = sp.add_parser("record"); r.add_argument("--date", required=True); r.add_argument("--answer", required=True)
    a = ap.parse_args()
    sys.exit(record(a) if a.cmd == "record" else prepare(a) or 0)
