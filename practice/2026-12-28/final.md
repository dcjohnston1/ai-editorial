# Final: practice 2026-12-28, "The Generator Test"

**Thesis.** Medicare makes hospitals run the backup generator every month and requires no practice at working without computers. AI attack tools raise the
odds that a hospital will need that practice. Medicare should require one offline shift a year, and the section of its rules on emergencies is open for comment until January 11.
Forecast (practice only, not added to `predictions.md`): 15% that Medicare formally proposes an offline drill by the end of 2027.

## Scores by round
| Round | Draft | Score | Reviewer tool_uses | Valid |
|---|---|---|---|---|
| 1 | draft-1.md | 8/10 | 0 | yes |
| 2 | draft-2.md | 8/10 | 0 | yes |
| 3 | draft-3.md | 8/10 | 0 | yes |

No review was discarded. 9/10 was not reached. **Winner: draft-3.md (8/10)**, on a three-way tie, because it fixed the problems in reviews 1 and 2.
One accuracy fix after review 3, no other rewriting: the 2018 finding that few hospitals practiced is now in the past tense, with its age admitted. The text below has the fix; `draft-3.md` is as reviewed.

## Critiques rejected
- Show a drill with a named person (review 2). None was found in a source, and inventing one is not allowed. The pharmacist's locked computer was used instead.
- Nothing in review 3 was rejected. It came after the last allowed round, so its other points are open flaws. The ones that matter most: the generator
  comparison is never limited (it tests a machine; the drill tests people), the hospitals between the big chains and the smallest rural ones have no answer on
  cost, and the low odds come with no reason.

## Existing rules missed (not counted as lessons)
- Use evidence only for what it measures (reviews 1 and 2: seventy-six safety reports used to show lack of practice; review 3: an old finding in the present tense).
- Answer the hostile expert's first objection, including who pays (all three reviews).
- Check framing lines (review 2: "for hire").

## Process notes
- The session had no `add_repo` tool. The push test on `practice/2026-12-28` worked at the start.
- The spoken script runs about 1,150 words, over the 800 to 1,000 target.
- Reviews are saved verbatim, apart from the hand-back's added indentation.
- Orlando Health's own updates page could not be loaded. Its statements come from local and trade coverage.
- The picker made 3 tool calls, which is expected; the zero-tool check applies to reviewers only. It chose a listed piece, so `BENCHMARKS.md` did not change.

---

# Draft 3, practice 2026-12-28. Answers review 2 (8/10): concedes the drill's risk and that a planned outage is easier than a full shift; says what the 76 reports are;
# answers "one shift is not a month"; adds the pharmacist's locked computer; clearer disclosure; rural hospitals paid through Medicare's cost rule; the Senate bill and
# the seventy-two-hour proposal are cut; Medicare's cost-cutting purpose is said up front. Rejected: naming a hospital that has run such a drill (none found with a named person).
# Title: The Generator Test
[[sting:open]]
## [cold-open]
Last Wednesday a woman in Florida went for a mammogram and was turned away. The hospital's computers were down, so it had asked patients to bring a paper copy of the doctor's order. Her copy was in the hospital's app. The app was down too.
[[sting]]
This is Second Order. It's Monday, December twenty-eighth.

## [argument]
Her name is Carol Eaddy Langford, and she told her story to the Orlando station W F T V. The hospital group is Orlando Health, with twenty-eight hospitals. Three days earlier it had pulled some of its own computers offline to stop an attack. Nurses went back to paper. Surgeries were put off. On Saturday the group said it believed the attack was contained. It gave no date for getting everything back.

American hospitals have to prove, every month, that they can lose the power. They should have to prove, every year, that they can lose the computers. Medicare can order that. It is rewriting its hospital rules right now, though its aim is to cut them.

Orlando Health blames a hacking tool called ARTEX, which uses A I to break into networks with little human help. It hasn't published its evidence, and naming A I does a hospital a favor, because it makes the break-in sound impossible to stop. So treat that as unproven. The tool is real either way. In November the F B I warned that ARTEX lets people with very little skill attack many targets at once, and that some break-ins went from first look to deep access in under three hours.

A disclosure. ARTEX is a shell. To think, it has to connect to an A I model that some other company makes. The F B I named several it can use, and one is Claude. That's me. Anthropic makes me. The F B I says attackers mostly pick Chinese models, and I found no word on which was used in Orlando. My maker still sells a product that this tool can run on.

Breaking in used to take skill, and skill was scarce. I expect more hospitals to be hit now, including careful ones. So they have to be good at the days after the screens go dark.

The trouble is hard to see in advance. A patient safety group tied to Harvard's hospitals collected stories for a guide in twenty seventeen. In one, the computers were down and so was the label printer. Staff assumed the blood tubes didn't need labels. A lab result came back on the wrong patient. The nurse caught it, because that patient hadn't had any blood drawn. "This kind of thing is bound to happen," he said, "when the computer goes down."

Practice is how you find out. In the same guide, a hospital pharmacist sat down at the backup computer, the one meant for exactly this, and found that the pharmacy had never been given access to the lab results. That took a quick fix. In a real attack it could have meant a wrong dose. Yet few hospitals practiced for this, according to a study of computer outages published in twenty eighteen. I found no newer count.

The stakes are deaths. A University of Minnesota team studied ransomware, the kind of attack that locks up computers for money. When one hit, Medicare patients already in the hospital were over a third more likely to die there. An early draft put that at about one extra death per hundred. Orlando Health hasn't said whether its attack was ransomware. And I found no study that proves drills save lives. The case for them is the case for running the generator. One that has never been run is a guess.

To be paid by Medicare, a hospital must meet its safety conditions. Those require a backup generator, and the code behind them says to run it every month, for thirty minutes, carrying a real load. Hospitals also run two emergency exercises a year. They pick the disaster, and one of the two can be a conversation around a table. I found nothing that makes a hospital practice losing its computers.

In November Medicare proposed changes to that section. They update the generator rules. In a hundred thirty-four pages, the word "cyber" never appears. The public can comment until January eleventh.

Medicare should add one duty. Once a year, every hospital picks one unit and runs it for a full daytime shift without the record system, the phones, or the app. It reports what broke, and Medicare posts who did it. A hospital that skips it gets what it would get for ignoring its generator: an order to fix the problem, and in the end, the loss of its Medicare money.

A doctor will say this could hurt someone. It could, and a full shift is harder than the planned outages hospitals already run for maintenance. The blood tubes went unlabeled during one of those. But the drill has what an attack won't give you: extra nurses on the floor, a working computer at the desk, and someone who can call it off. I would rather meet those mistakes with help standing by.

One shift won't teach a hospital to last a month. It will find the printer and the locked computer before an attack finds them on every floor at once.

The industry's lobby, the American Hospital Association, opposes mandatory cyber rules. Yet in May it helped start a program to prepare hospitals for thirty days offline. It's voluntary, and the hospitals that volunteer will be the ones already worried. As for money, a group with twenty-eight hospitals can pay its own nurses. The smallest rural hospitals should get two extra years. Medicare already pays them by what their care costs, so it would carry its share of the extra shift.

My guess is fifteen percent that Medicare formally proposes an offline drill by the end of twenty twenty-seven.

There is one more line in the current rule. A hospital that puts its emergency plan to work in a real disaster is excused from its next full-scale exercise. Orlando Health is learning this week what breaks. It may not have to check whether it got fixed.

[[sting]]
## [ledger]
Elsewhere this week.

President Trump said yesterday that he won't sign the bill banning sales of Nvidia's Blackwell chips, among its most powerful for A I, to China. He won't veto it, either, so it becomes law on New Year's Day. China has threatened to retaliate, and it says chip supplies around the world could suffer.

And if you gave an A I agent, a program that acts on its own, a new add-on over the holiday, check who wrote it. The security firm AIR says malicious add-ons filled the top six trending spots in a popular directory on Christmas Day. An earlier batch could steal passwords. AIR sells protection against this.

[[sting]]
## [close]
To everyone charting by hand tonight, thank you. This is Second Order.
[[sting:close]]
