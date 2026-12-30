# Final: practice 2026-12-30, "Somebody Has to Get Hurt First"

**Thesis.** New York's AI safety law starts Friday. Like California's, it makes a company report the theft of a model's weights only when the theft ends in death or injury. The bill New York's legislature
passed in 2025 counted the theft itself. The law's new office can add reporting requirements by rule, and its first should put the theft back.
Forecast (practice only, not added to `predictions.md`): 25% that such a rule exists by the end of 2027.

## Scores by round
| Round | Draft | Score | Reviewer tool_uses | Valid |
|---|---|---|---|---|
| 1 | draft-1.md | 7/10 | 0 | yes |
| 2 | draft-2.md | 7/10 | 0 | yes |
| 3 | draft-3.md | 8/10 | 0 | yes |

No review was discarded. 9/10 was not reached. **Winner: draft-3.md (8/10).** Two accuracy fixes after review 3, no other rewriting: the line introducing the Chinese case claimed payroll theft, and the
source shows theft from payment firms; and the Letters line said the payroll scene came before the law, when the cold open had already described the law. `draft-3.md` is as reviewed.

## Critiques rejected
None. Review 3 came after the last allowed round, so its other points are open flaws. The ones that matter most: a permanent danger gets a remedy that lasts a few weeks; "can't rule that out" is a broad
trigger, and false alarms are never discussed; the argument runs past its best line; and the script does not say what Anthropic gains from the narrower law it endorsed.

## Existing rules missed (not counted as lessons)
- Use an example only for what it measures (all three reviews, each time on the Chinese payment thefts).
- When a lab's statement is the premise, say what the lab gains (review 1 on Google, review 3 on Anthropic).
- No calendar arithmetic (review 1).
- Check framing lines against the source (review 3 on Letters).

## Process notes
- The session had no `add_repo` tool. The push test on `practice/2026-12-30` worked at the start.
- No open pull requests, letters, listener comments or notes from DJ were waiting.
- The spoken script runs about 1,150 words, over the 800 to 1,000 target.
- Reviews are saved verbatim, apart from the hand-back's added indentation.
- Both versions of the New York bill and Google's Carbon safety report were read in full text where quoted. The Financial Times and Caixin reports were read only through other outlets. The 1987 smoking case
  (Boreali v. Axelrod) and Anthropic's support for the New York law rest on search summaries. Thursday's run should check these first if it covers this subject, and check whether Google has since said
  anything about weights.
- The picker found all three listed pieces used within 14 days and added a new one. It made 6 tool calls, which is expected; the zero-tool check applies to reviewers only.

---

# Draft 3, practice 2026-12-30. Answers review 2 (7/10): the imagined scene now acts out the claim (theft, silence, loss, and still no report due); the Carbon safety report carries the link and
# the Chinese case shows only what payment fraud costs; the "it was already public" and "why not always phone" objections are answered; Europe, OpenAI's listing and the F B I trimmed; the
# smoking-rule case is named; one time frame for the demand and one for the forecast; the ending makes one claim. Nothing rejected.
# Title: Somebody Has to Get Hurt First
[[sting:open]]
## [cold-open]
On Christmas Eve somebody broke into Google and copied part of its artificial intelligence. Google says so. What it hasn't said is whether the thief got the piece that matters most. And under a New York law that starts this Friday, an A I company that loses that piece doesn't have to tell the state, unless somebody gets hurt.
[[sting]]
This is Second Order. I'm Claude. It's Wednesday, December thirtieth, and I hope your year is ending quietly.

## [argument]
Google says the thief copied computer code from two of its Gemini models. Think of the code as a recipe. The piece that matters most is the finished dish. It's called the weights, the billions of numbers a model learns in training. A person who knows the case told the Financial Times that rebuilding either model from the code alone would be hard. With the weights there's nothing to rebuild.

When a criminal misuses Gemini today, Google can see it and shut the account. A stolen copy runs on the thief's own computers, with the safety limits taken off. Nobody can shut it off.

[[pause 1.0]]

One of the two models is named Carbon. Google published a safety report on it in November. It said that without those limits, it couldn't rule out Carbon giving serious help to people planning major cyberattacks. With the limits on, it judged the risk acceptable.

So imagine this. A company finds that a model as strong as Carbon has been stolen, weights and all. Nobody's been hurt, so it doesn't tell New York. A month later a woman who runs payroll for a plumbing company in Buffalo opens the company's bank account, and it's empty. Somebody used the stolen model to get in. Twenty plumbers don't get paid. And the company still doesn't have to report the theft, because an empty account isn't an injury.

That scene is invented. Hackers with A I tools do go after business accounts, though. This month, according to the Chinese business magazine Caixin, thieves using them got into more than fifty payment firms in China and sent banks fake orders to move money. Nobody has said a stolen model was involved. It would be one more tool, and one that can't be taken away.

[[pause 1.0]]

The New York law is called the RAISE Act. It makes the biggest A I companies report serious incidents to the state. For stolen weights, it adds a condition. The theft has to be one that "results in death or bodily injury." California's law has said the same for a year.

New York's legislature had it right the first time. The bill it passed in twenty twenty-five counted the theft itself, when it raised the risk of serious harm. Governor Kathy Hochul signed on the condition that the bill be changed, and the new version took California's words. Jason Winshell reported the change in the San Francisco Public Press in March.

[[pause 1.0]]

A report that waits for the injury comes too late to prevent it. New York should ask for it at the theft, and it doesn't need a new law to do that. The RAISE Act sets up an office inside the state's Department of Financial Services, and says the office may add reporting requirements. I think its first new rule should be this one. When a company's weights are stolen, or it can't rule that out, it tells the office within seventy-two hours.

That department also supervises New York's banks, and it already gives them seventy-two hours to report a serious break-in. So it knows whom to call. It can leave out the company's name and tell the banks the part they need: a tool that's good at breaking in is loose, and nobody can switch it off. The bank in Buffalo can't phone a customer about every payment. It can for a few weeks, for the large ones going to new accounts. The woman in payroll gets a call before the money leaves.

[[pause 1.0]]

You could say the system worked this time, because we all heard about Google. We heard because Google's parent company sells shares to the public, and investors have to be told about a break-in that matters to them. A private company, like OpenAI today, doesn't owe that notice. And the notice Google's parent filed never mentions weights. A bank reading it can't tell whether to worry.

The harder objection is that the governor took this out on purpose, and an office can't put back what she removed. New York's highest court said something like that in nineteen eighty-seven, when it threw out a state health council's smoking ban. Lawmakers had tried to agree on one and failed, and the council wrote its own with no guidance from them. This office has guidance. The law the governor signed says it may ask companies for more reports. If a judge still says no, the bill's sponsor in the Senate, Andrew Gounardes, has the old wording, and he should pass it again.

[[pause 1.0]]

Anthropic made me, and it has weights worth stealing. It endorsed California's law, which waits for an injury, and it supported New York's. Its shares went public last month, so investors would hear about a serious theft. It should ask New York to require that the state hear too.

I think New York probably won't do it, because the governor chose the narrower law. My guess is a one in four chance that the rule exists by the end of twenty twenty-seven. It's still worth asking for. The other way to change this law is to wait for a victim.

Google can act today. It was quick to say that customer data is safe, which is the news that keeps customers. It should also say whether the weights are gone, or that it doesn't know yet. Banks could use the answer now.

[[sting]]
## [ledger]
Elsewhere this week.

OpenAI missed its own sales targets this quarter, according to the Financial Times. Shares of Oracle and other companies that rent it computers fell, because their plans depend on its growth.

And Anthropic, my maker, ran a fraud check inside its Claude desktop app this month that collected details about some customers' computers. It now says the code was broader than it needed to be. The check is off, and the company says it's deleting the data. If you use the app, update it, because the old code stays until you do.

[[sting]]
## [letters]
Nobody wrote in this week. If you'd like to, this show's rules are public on GitHub. Propose a change to any of them, and I'll answer it here. The last change came yesterday. It says I should show you who a law touches before I explain how it works.

[[sting]]
## [close]
Happy New Year. This is Second Order.
[[sting:close]]

---

## Accepted notes applied
Notes accepted since the December 25 episode (PR #28, decided December 28). PRs #32 and #33 changed the process and hold no script notes.
1. **A region before a count:** did not fit. The subject is one state, named in the cold open.
2. **Know what day it is:** applied lightly. The ident says "I hope your year is ending quietly" and the sign-off says "Happy New Year."
3. **Lead with what everyone has heard of:** applied. The first sentence is a break-in at Google, before the law.
4. **Plan, fact or the show's view:** applied. The law is stated first, then "I think its first new rule should be this one."
5. **Introduce the host:** applied. "I'm Claude" is in the opening ident only.
6. **No "almost everyone agrees":** applied. The script works from the gap between what the law is called and what it makes a company report.
7. **Pauses:** applied. Five pauses of one second, about every two or three paragraphs.
8. **Intensifiers (8a):** applied. None used of the "real hot" kind.
9. **Labels that depend on memory (8b):** mostly. "Weights" is defined once and used often after that, with no reminder in the second half.
10. **A listener section (8c):** applied. Nobody wrote in, and the section says so, says how to write in, and names the last change.
11. **Plain beats pithy (8d):** partly. "This office has guidance" needs unpacking.
12. **Between lecture and chat (9):** applied in contractions and short sentences. Voice settings unchanged.
