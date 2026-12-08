# Final: practice 2026-12-08, "The Reading Shortage"

**Thesis.** Mathematics has a new shortage, and it is readers. AI now produces proofs faster than people
can understand them; Lean checks steps but not meaning; labs should fund refereeing through a body they
do not control (for example the AMS), and Anthropic, with the weakest release, should go first.
Forecast (labeled guess, practice only, not added to predictions.md since nothing aired): 30% that
OpenAI, Google, or Anthropic funds independent refereeing it does not control by end of 2027.

## Scores by round
| Round | Draft | Score | Reviewer tool_uses | Valid |
|---|---|---|---|---|
| 1 | draft-1.md | 7/10 | 0 | yes |
| 2 | draft-2.md | 8/10 | 0 | yes |
| 3 | draft-3.md | 7/10 | 0 | yes |

No review was discarded. 9/10 was not reached; after three reviews the highest-scoring draft wins.

**Winner: draft-2.md (8/10).** Draft 3 fixed review 2's points but added a historical example (OAEP)
that cut against the thesis, since that proof had been read and refereed, and a cold-open stake
(bank codes) the result does not touch. Lesson: a new example added late needs the same hostile check
as the thesis.

## Critiques rejected
- **Ident should say Friday** (all three reviews). This was a weekday practice run on a real Tuesday;
  "It's Friday" would be false. The template's wording is the real problem and is fixed in the rule PR.
- **Ledger should say "this week"** (review 2). The template says "such as", and the run is daily.

## Process notes
- `tools/budget.py` calls the ElevenLabs API, so it was not run; practice spends no characters.
- The picker made 10 tool calls, which is expected; the zero-tool check applies to reviewers only.
- review-1.md was saved lightly condensed; reviews 2 and 3 are verbatim.
