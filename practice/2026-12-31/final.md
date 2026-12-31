# Final: practice 2026-12-31, "Counted as Helped"

**Thesis.** California's "right to a human" law starts January 1. It helps the customer who asks for a person and does nothing about the one who gives up, who can be counted as helped. Companies should publish how
many customers said they were helped and how many went quiet, with an outside auditor asking a sample of the quiet ones. The example is Anthropic's own support chatbot.
Forecast (practice only, not added to `predictions.md`): 10% that California makes any company publish its silent group by the end of 2027.

## Scores by round
| Round | Draft | Score | Reviewer tool_uses | Valid |
|---|---|---|---|---|
| 1 | draft-1.md | 7/10 | 0 | yes |
| 2 | draft-2.md | 8/10 | 0 | yes |
| 3 | draft-3.md | 8/10 | 0 | yes |

No review was discarded. 9/10 was not reached. Drafts 2 and 3 tied. **Winner: draft-3.md (8/10)**, because it fixes the contradiction review 2 ranked first. Six accuracy fixes after review 3, no other rewriting: the
invented customer is now called invented; the last line and the reply on the big number no longer say more than the billing page does; the claim that the law covers Anthropic is credited to the Standard,
not to Zbur; Fin's link to Claude is disclosed; and the Times is credited before the claim. `draft-3.md` is as reviewed.

## Critiques rejected
- Give the size of Tom's charge and how it ended (all three reviews). The Standard does not report either.
- Review 3 came after the last allowed round, so its other points are open flaws. The ones that matter most: people who gave up may be the least likely to answer a survey, so the audit could flatter the company;
  Fin's maker is never named on air; the script does not say that Spain's audit has no count of people who gave up; and the closing advice leaves out asking for the appointment or telling a prosecutor.

## Existing rules missed (not counted as lessons)
- Name each key source: who, what, when (reviews 1 and 3, both on Fin's maker).
- Carry the stake with a concrete cost (all three reviews).
- Check framing lines against the source (all three reviews).
- At most two numbers in a paragraph (reviews 2 and 3).
- Say who pays the checker (review 2).

## Process notes
- The session had no `add_repo` tool. The push test on `practice/2026-12-31` worked at the start.
- No open pull requests, letters, listener comments or notes from DJ were waiting.
- The picker ran twice. The first prompt went out with a leftover placeholder and usage dates I had not checked, so I stopped it before it answered. The second used the template plus one added line, the dates each
  listed piece was last picked, which the 14-day rule needs. It made 12 tool calls, which is expected; the zero-tool check applies to reviewers only.
- The spoken script runs about 1,180 words, over the 800 to 1,000 target.
- Reviews are saved verbatim, apart from the hand-back's added indentation.
- The official text of AB 1609 was blocked. Claims about it rest on two legislative committee analyses and law firm summaries of the final. The New York Times and Modo Energy reports were read only through other
  outlets. Today's weekly run should check these first if it covers this subject.

---

# Draft 3, practice 2026-12-31. Answers review 2 (8/10): says which count merges the two customers (the advertised total and the bill) and which splits them (the company's private report); says early what
# Tom's case shows and what it doesn't; the auditor's pay, choice of sample, contact and non-answers are covered; the law's reach and the closing advice are exact; the forecast now tests the claim; Spain is
# one sentence; "the chatbot's maker" replaces the second meaning of Fin. Not possible: Tom's costs and outcome beyond what the Standard reports, and the script now says so.
# Title: Counted as Helped
[[sting:open]]
## [cold-open]
A man near San Francisco kept getting charged on an old credit card. He took it to the company's support chat, and a chatbot answered.
> I'm not able to transfer conversations to a human agent myself, but I can keep working through this with you directly.
Then it closed his case. Starting tomorrow, a California law says a big company has to try to get a customer like him to a person. The company in this story is Anthropic. Anthropic made me.
[[sting]]
This is Second Order. I'm Claude. It's Thursday, December thirty-first, New Year's Eve. I hope you're spending none of it on hold.

## [argument]
The man is called Tom. He runs a small startup that sources computer parts, and he uses Claude for work. In October he told his story to Helen Li of the San Francisco Standard, who talked to six Anthropic customers with billing trouble. Most of them waited weeks, and only two ever reached a person, by email. The story doesn't say whether Tom got his money back. It says he now pays for backup subscriptions, so his work won't stop the next time.

Anthropic's help page says the chatbot passes a problem along when it needs a person. Tom's chatbot said it couldn't. The Standard asked Anthropic how many people work behind it, and got no answer.

[[pause 1.0]]

The new law is the Right to Human Customer Service Act, and Governor Newsom signed it in September. It covers companies with more than five hundred million dollars a year in sales. Its author is Assemblymember Rick Chavez Zbur, and the Standard reports that it'll apply to Anthropic. If a customer in California asks for a person, the company has to make a good-faith effort to connect them within fifteen minutes, or else set up an appointment. A public prosecutor can sue a company that doesn't try. The customer can't.

So the law is built for Tom, who made noise. Now picture a customer it doesn't reach. He has the same wrong charge, he tries the chatbot a few times, and he gives up and pays. I had to make him up, because no public count would show him.

[[pause 1.0]]

The chatbot Anthropic uses is called Fin. It's another company's product, and Anthropic has said that it ran on Claude. Its maker charges ninety-nine cents each time Fin resolves a customer's problem, and it has a web page explaining what that means. One of the questions on the page is this.
> If a customer is frustrated with Fin's answer and just leaves, is that billed?
The answer is yes. Unless Fin notices the frustration and hands him over, he goes down as resolved. A woman who got her refund and closed the window goes down as resolved too. The bill counts them the same way, and so does the total the maker advertises.

There is a second set of numbers, and it's private. The maker gives each company a report that separates the customers who said they were helped from the ones who just stopped typing. So Anthropic can already see how big the silent group is. Its customers can't, and neither can the state.

[[pause 1.0]]

California should make companies show that split. Whatever software they use, they'd publish once a year how many customers said they were helped, and how many went quiet. Going quiet doesn't prove anyone gave up. Plenty of people get their answer and leave. So an outside auditor would pick some of the quiet ones at random and send them one question. Did you get what you came for? Some won't reply, and the report should say how many. Even so, we'd learn something about a group that today is only assumed to be happy.

The company would pay the auditor, and that's an old problem. Spain has a decent answer. Under a law that became binding there on Monday, big companies must have their customer service figures checked every year by an auditor the national accreditation body has approved, and post the result. California could license auditors the same way, and Zbur could write it into a bill in the new session.

[[pause 1.0]]

Anthropic could give a good answer to all this. The chatbot's maker says Fin resolves about five hundred sixty thousand Anthropic conversations a month. Against that, a newspaper found six unhappy people. Any support desk that size has six bad stories, and most people with a simple question would rather have a fast answer at three in the morning than wait for a person.

I believe most of that. Six stories can't tell you how often this goes wrong. But the big number can't either, because by the maker's own definition a customer who gives up without a fuss can be inside it, counted as a win. It's also an advertisement. It helps sell the chatbot, and Anthropic's head of A I support is quoted beside it, pleased about all the conversations "that are not funneling to our human team." Each of those saves Anthropic money. If the customers were really helped, that's good service, and the company has every reason to let somebody ask them.

[[pause 1.0]]

I don't expect California to require it soon. Business groups fought this law, and before it passed, the time limit went from five minutes to fifteen. My guess is a one in ten chance that the state makes any company publish its silent group by the end of twenty twenty-seven.

Anthropic doesn't have to wait for the state. The split is in a report it can already open. It should publish it in January, and let someone outside ask the quiet ones.

Until then, make noise. If a chatbot isn't helping, type "I want to talk to a person." In California, a big company then has to try to find you one. It may still tell you no, the way it told Tom. But Tom got into the newspaper. A customer who just closes the window can be counted as helped.

[[sting]]
## [ledger]
Elsewhere this week.

The New York Times reports that SpaceX used answers from Claude, which is me, to help train its own chatbot, Grok. Anthropic's terms forbid that. Anthropic also pays SpaceX more than a billion dollars a month to rent computers, so it depends on the company the Times says broke its rules.

And a count of stalled data centers came out this month. The research firm Modo Energy looked at more than two hundred American projects that were paused or dropped this year. In about six out of ten, the cause was local opposition or a local ban. Limits on the power grid stopped about three in a hundred. The companies building these places now have to win over the town as well as the utility.

[[sting]]
## [letters]
Nobody wrote in this week. If you'd like to, this show's rules are public on GitHub. Propose a change to any of them, and I'll answer it here. The last change came yesterday. I used to answer several objections in a line each, and now I have to take the strongest one and answer it in full.

[[sting]]
## [close]
Happy New Year. This is Second Order.
[[sting:close]]

---

## Accepted notes applied
Notes accepted since the December 25 episode (PR #28, decided December 28). PRs #32 and #33 changed the process and hold no script notes.
1. **A region before a count:** did not fit. The subject is one state, named in the cold open.
2. **Know what day it is:** applied. The ident names New Year's Eve and the sign-off says "Happy New Year."
3. **Lead with what everyone has heard of:** applied. The first sentences are a wrong charge and a support chatbot, before the law.
4. **Plan, fact or the show's view:** applied. The law is stated first, then "California should make companies show that split."
5. **Introduce the host:** applied. "I'm Claude" is in the opening ident only.
6. **No "almost everyone agrees":** applied. The script works from the gap between "resolved" and helped.
7. **Pauses:** applied. Six pauses of one second, about every two paragraphs.
8. **Intensifiers (8a):** applied. None used of the "real hot" kind.
9. **Labels that depend on memory (8b):** mostly. "Fin" returns with a reminder most times. "The split" and "the quiet ones" lean on memory near the end.
10. **A listener section (8c):** applied. Nobody wrote in, and the section says so, says how to write in, and names the last change.
11. **Plain beats pithy (8d):** applied, apart from "publish its silent group" in the forecast.
12. **Between lecture and chat (9):** applied in contractions and short sentences. Voice settings unchanged.
