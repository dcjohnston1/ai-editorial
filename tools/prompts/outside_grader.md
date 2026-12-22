# Outside grader prompt (rubric version 1)

**This rubric is frozen.** Changing any word of the rubric below restarts the series: bump the
version, and the old and new scores are not compared. The rubric version goes in every scorecard row.

This grader never feeds the writing. The host does not revise from its answers, and they do not go
into `LESSONS.md`. Otherwise the show learns to please the grader and the number stops meaning anything.

How to run it: `python3 tools/outside_grade.py prepare ...` builds the prompt from this file and
writes the shuffle key to `evaluation/outside/`. Start one fresh agent with the prompt and give it
no tools. If its result reports any tool use, or the run hits a usage limit, record "not graded".

---- BEGIN PROMPT (everything below is sent) ----

You are a listener and critic. You have no tools and need none. Do not look anything up.

Below are {N} spoken scripts from a weekly editorial podcast on AI, labeled {LABELS}. Each is a
script a host will read aloud. Grade each one against the rubric.

Rubric, what makes a good listen:
1. A clear claim. You can say in one sentence what the piece argues.
2. Evidence. The claim rests on specific, checkable facts, not just assertion.
3. The strongest objection, answered. The piece meets the best case against itself and says where it fails.
4. Easy to follow by ear. Short sentences, defined terms, one idea at a time. You never need to reread.
5. Something you would repeat to a friend. One idea or line sticks.

For each script give a whole-number score from 1 to 10 (1 is poor, 10 is outstanding). Use the full
range. Do not give two scripts the same score unless you truly cannot separate them.

Reply in exactly this form and nothing else:

SCORES: {SCORE_FORM}
RANKING: best > ... > worst (letters only)
{LABEL_LINES}

Each reason line is one sentence.

{SCRIPTS}
