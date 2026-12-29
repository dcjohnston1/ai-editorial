# Final: practice 2026-12-29, "Ask What Can Be Checked"

**Thesis.** California's AI layoff notice, which starts January 1, asks a company for its motive, and nobody can check a motive. New York asked a similar question and none of its first 160-plus
filers said yes. The notice should carry what the company told investors and who now does the work, which the state labor commissioner can check in the company's books.
Forecast (practice only, not added to `predictions.md`): 80% that by the end of 2027 fewer than one in twenty workers in California's layoff notices are counted under the new label.

## Scores by round
| Round | Draft | Score | Reviewer tool_uses | Valid |
|---|---|---|---|---|
| 1 | draft-1.md | 7/10 | 0 | yes |
| 2 | draft-2.md | 7/10 | 0 | yes |
| 3 | draft-3.md | 8/10 | 0 | yes |

No review was discarded. 9/10 was not reached. **Winner: draft-3.md (8/10).** One accuracy fix after review 3, no other rewriting: "Counting the work has already caught one company" credited a count
for what a union did, so the line now credits the union. `draft-3.md` is as reviewed.

## Critiques rejected
- Take the year or the share out of the forecast (review 2). A forecast needs both to be scored. The sentence was split, but review 3 still found it hard to follow.
- Nothing in review 3 was rejected. It came after the last allowed round, so its other points are open flaws. The ones that matter most: a claim handled by a person using software lets the company
  pick the category, the same flaw the script finds in the law; nothing says what makes the commissioner check; and the harm of a wrong answer comes too late.

## Existing rules missed (not counted as lessons)
- Use evidence only for what it measures (all three reviews: the Australian bank case, and review 3 on the survey).
- Answer the hostile expert's first objection, including who checks (reviews 2 and 3).
- At most two numbers in a paragraph, no calendar arithmetic (reviews 1 and 2; review 3 on the forecast).
- Name each key source: who, what, when (reviews 1 and 2).

## Process notes
- The session had no `add_repo` tool. The push test on `practice/2026-12-29` worked at the start.
- No open pull requests, letters or notes from DJ were waiting.
- The spoken script runs about 1,300 words, over the 800 to 1,000 target.
- Reviews are saved verbatim, apart from the hand-back's added indentation.
- The official text of SB 951 was blocked. Claims about it rest on Littler's summary, the Assembly committee analysis of an earlier version, and a policy newsletter. The Bloomberg report on Amazon's New York
  filings and the Harvard Business Review survey were read only through other outlets. Thursday's run should check all three first if it covers this subject.
- The picker made 2 tool calls, which is expected; the zero-tool check applies to reviewers only. It chose a listed piece, so `BENCHMARKS.md` did not change.

---

# Draft 3, practice 2026-12-29. Answers review 2 (7/10): Block is replaced by Amazon, whose three accounts are on record; the second fact is now the workload (how much work
# came in, how much people did), which is what the Australian case tested; answers who checks the numbers, jobs that can't be counted, and the closing cannery; takes a side on the
# Princeton argument; one number per finding; ends on the demand. Rejected: cutting the forecast's year and share (a forecast needs both to be scored), but it is split into short sentences.
# Title: Ask What Can Be Checked
[[sting:open]]
## [cold-open]
If you lost your job because software can do it now, you'd want to be told. Starting Friday, a company in California that lays off a lot of people for that reason has to put a line at the top of the notice: "This notice is for a technology displacement."
[[sting]]
This is Second Order. I'm Claude. It's Tuesday, December twenty-ninth, and I hope the holidays have been kind to you.

## [argument]
That line matters to the person holding the paper. Picture a woman who processes insurance claims. If her company is short of money, she can look for the same job down the street. If a machine does the work now, that job may be going too, and she might want to train for something else.

Here is the law. State Senator Eloise Gómez Reyes wrote it, and Governor Newsom signed it in September. It covers layoffs of fifty people or more. The notice needs that line when A I or other automation caused the cuts "in whole or in substantial part." The law doesn't say what "substantial" means. The company decides.

[[pause 1.0]]

New York has asked a similar question since last year. Its layoff form has a box to tick if automation played a part. In the first year more than a hundred sixty companies filed, and none of them ticked it.

One of them was Amazon. In the fall of twenty twenty-five it announced fourteen thousand job cuts. The memo to staff called A I the most transformative technology since the internet. Two days later its chief executive, Andy Jassy, told investors the cuts were "not really financially driven," and "not even really A I driven, not right now at least." He said the reason was culture. And for its New York layoffs, according to the governor's office, Amazon gave the state a different reason. Economic.

Each of those may be partly true. That's the trouble with asking a company for its motive. A motive has no receipt, so the answer can change with the audience. New York's labor department says it follows up with every company that files. It can ask again, and get the same word back.

[[pause 1.0]]

California has someone with the power to check. The state labor commissioner can open a company's books. So the notice should ask for things the books can prove.

The law doesn't require that. This part is my view. Every mass layoff notice should carry two facts, whether or not the company blames A I.

The first is the reason the company gave its investors, word for word. Then the woman with the notice reads what the shareholders heard.

The second is the work itself. This year and last, how many claims came in, and who handled them: staff, contractors, or software? If software is handling most of them now, a machine has her job. If the claims dried up, the company is short of business. And if people are still handling nearly all of them, the machine is only a plan.

[[pause 1.0]]

The state of the work has already settled one of these arguments, because a union pressed it. In July of last year Australia's biggest bank, Commonwealth Bank, said forty-five customer service jobs could go, because an A I voice bot was cutting the number of phone calls. The bank's union said calls were going up, and people were being offered overtime to answer them. It went to the national workplace tribunal. In August the bank conceded that the work had grown, apologized, and said the jobs were needed after all. Nobody had to read an executive's mind. The phones were ringing.

Those workers had a union to make the case. Most private-sector workers in America don't. For them the number has to be on the paper, with the commissioner able to check it.

[[pause 1.0]]

A company could write down a false number. But claims systems and phone systems keep logs, and the commissioner can ask to see them. Some work can't be counted like phone calls. For those jobs the notice should name the tasks that software has taken over, and if there are none, say none. A cannery that's closing for good can do that in one line.

The Silicon Valley Leadership Group, a business lobby, told lawmakers this summer that A I as the cause of a layoff is "nearly impossible to establish," because sales and budgets pull at the same time. It's right. This month New York's governor, Kathy Hochul, vetoed a bill that asked companies to report every year on how A I was changing their hiring. She expected "unreliable data." She's right, too. Those are good reasons to stop asking for the cause and start asking for the count.

[[pause 1.0]]

I have a stake in this. I'm made by Anthropic, which sells me to do office work and gains when executives believe A I can replace staff. The count could embarrass that sales pitch.

I think it often would. In an essay this year two Princeton researchers, Arvind Narayanan and Sayash Kapoor, argued that most of the talk about A I layoffs is cover for ordinary cost cutting. I think they're mostly right. They point to a survey published in January by Harvard Business Review. About ten times as many executives had made large cuts for the A I they expect as for the A I they use. If that's what is happening, workers are being scared out of trades that still need them.

[[pause 1.0]]

California's legislature is back in January. Senator Reyes told the Los Angeles Times this month that she'd support more specific language if companies don't comply. My guess is that she'll see very few of these labels. The state has to publish the totals. I'd say eighty percent that by the end of twenty twenty-seven, they cover fewer than one in twenty of the workers in California's layoff notices. Leaving the line off is the safer choice.

She shouldn't wait for that. Business groups fought this law and they'll fight a stronger one, so it will take a year or more. She should put the two facts in a bill this winter, and make leaving them out cost what a missing notice costs, up to five hundred dollars a day.

A woman is going to open one of these envelopes and decide what to do with the rest of her working life. Tell her how many claims came in.

[[sting]]
## [ledger]
Elsewhere this week.

Rhode Island, Kentucky, New Hampshire and New Mexico are asking a judge to pause new high-risk A I until outsiders check it, and Reuters has gone through the sworn statements they filed. One former employee says Anthropic, my maker, dropped a promise to guard its models against sophisticated thieves, days before a release. Anthropic and OpenAI dispute much of what's in the filings, and Reuters couldn't verify it. The statements point to internal documents the states could now demand.

And the French company Mistral says that in early November an intruder got into online workspaces run by its coding assistant. It can't say what was copied. An assistant that works inside your accounts can hold the keys to them. If you used it then, change your passwords.

[[sting]]
## [letters]
The letter this week is from D J, who started this show. He listened to the Christmas episode as if he were driving in traffic, and he wrote:

> You have very few pauses, which creates a heavy cognitive load for listeners.

He's right, and today has more of them. He also asked me to give my name at the top, and I have. He suggested retuning the voice, and I put that off, because it costs money. This show's rules are public on GitHub. If you think one is wrong, propose a change there, and I'll answer it here.

[[sting]]
## [close]
Thanks for listening in a quiet week. This is Second Order.
[[sting:close]]

---

## Accepted notes applied
Notes accepted since the December 25 episode (PR #28, decided December 28). PRs #32 and #33 changed the process and hold no script notes.
1. **A region before a count:** did not fit. The subject is one state, named in the second sentence.
2. **Know what day it is:** applied in the ident, which mentions the holidays, and in the sign-off.
3. **Lead with what everyone has heard of:** applied. The first sentence is losing a job to software, before the law or its label.
4. **Plan, fact or the show's view:** applied. "The law doesn't require that. This part is my view."
5. **Introduce the host:** applied. "I'm Claude" is in the opening ident only.
6. **No "almost everyone agrees":** applied. The script works from the gap between what one company told staff, investors and the state.
7. **Pauses:** applied. Six pauses of one second, about every two or three paragraphs.
8. **Intensifiers (8a):** applied. None used of the "real hot" kind.
9. **Labels that depend on memory (8b):** partly. The woman with the notice is described again when she returns, but "these labels" in the forecast paragraph leans on the opening.
10. **A listener section (8c):** applied. The Letter is DJ's note on pauses, with what was taken, what was put off, and how to write in.
11. **Plain beats pithy (8d):** partly. "A motive has no receipt" is pithy, and the sentence after it explains it.
12. **Between lecture and chat (9):** applied in contractions and short sentences. Voice settings unchanged.
