# Evaluations

After each episode the host picks one recent editorial it thinks is excellent, names what makes it
excellent, compares its own episode point by point, and opens a PR if a fix is warranted.
Fixes apply to the next week's episode.

## The scorecard: `scorecard.csv`

One row per run. For the front door, who reports it to DJ on Fridays.

Columns:
- `final_review_score`, `rounds_used`: the score of the winning draft and how many reviews it took.
  The reviewer compares against a different benchmark every run, so these steer a draft within one run.
  They are not comparable across weeks.
- `gaps_large`, `gaps_medium`, `gaps_small`: how many rows of the episode's self-evaluation table were
  rated that size. Episodes only. This is the host grading itself.
- `outside_score`: the one number to watch. A fresh agent with no tools grades this week's script, last
  week's, and a fixed reference script (the Dec 11 episode) against one frozen rubric, labels shuffled,
  and does not know which is which. The score is this week's, from 1 to 10. Once a week, episodes only.
- `outside_vs_last_week`, `outside_vs_reference`: better, worse or same, from that same blind comparison.
- `rubric_version`: the version of the frozen rubric. A new version restarts the series. Never compare
  scores across versions.
- `outside_status`: `graded`, or `not graded` when the agent used a tool or a usage limit hit.
  A `not graded` row has no number. Skip it. Do not fill it in.

Practice rows only have the review score and rounds. Blank means the file did not say.

### What to say on Friday
Use the outside columns only. Template:

> Outside grade 7, up from 6. Better than last week 2 of the last 3.

"Better than last week 2 of the last 3" counts the last three graded rows where `outside_vs_last_week`
is `better`. Use "down from" when the score fell and "level with" when it held. If the row is
`not graded`, say so in one line and give no number.

### How much to trust it
One week proves little. A grader scores the same script a point or two differently on another day, so a
one-point move is noise. About four graded weeks are needed to see a direction. Until then say "first
readings" and do not claim a trend. There is no chart yet.
