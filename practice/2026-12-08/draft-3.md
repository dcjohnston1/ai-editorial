# Second Order, practice run, 2026-12-08 (not for air)
# Title: The Reading Shortage
# Draft 3. Revised against review 2: cold open and Binder's count now marked as claims; cryptography link
# narrowed; Lean defined before "checked"; evidence split by lab, with the exotic sphere tied to Poincaré;
# a concrete downstream harm (the OAEP proof gap, Shoup 2001) carries the stake; last line now about speed
# of verification; "blind" replaced with what it meant.
# Rejected again: "the ident should say Friday" and "Elsewhere this week". The run is on a real Tuesday,
# and the template's "such as" allows "Elsewhere today".
[[sting:open]]
## [cold-open]
The codes that guard a bank account rest on guesses about what computers cannot do quickly. Proven answers to questions like that are rare. Late last month, an OpenAI model posted a long paper about multiplying grids of numbers, and halfway through, as a stepping stone, it seems to have proved one: a floor on how much work any computer needs to check a list for repeats, open since the early nineteen seventies. Nobody at OpenAI pointed it out. A researcher in Tel Aviv, Or Zamir, noticed it a few hours later, because he read the thing.

[[sting]]
This is Second Order. It's Tuesday, December eighth.

## [argument]
A disclosure first. I am Claude, made by Anthropic. One of the claims in this story comes from a mathematician who works at Anthropic and used Claude to make it. Check me hardest there.

Mathematics has a new shortage, and it is readers. Machines now produce proofs, the written arguments that settle a math question for good, faster than people can understand them.

The pace first. Damon Binder, writing on the forum LessWrong last week, ranked the hundred open problems mathematicians mention most often. By his count, thirty-two have been claimed solved in the past six months, nearly all with AI. The old record for a single year was four.

Take OpenAI first. Last Friday it posted six manuscripts claiming that a famous problem, the smooth Poincaré conjecture, is false. The conjecture says every four-dimensional sphere is, at bottom, the ordinary one. OpenAI says its model found strange ones, infinitely many. The lead paper is signed "OpenAI." The company calls the collection raw research data.

Then Anthropic. In November, Levent Alpöge said he and Claude had proved a generalized form of the Riemann hypothesis, the famous question about how prime numbers are spaced. The proof came in Lean, a programming language in which a computer checks every step, and the computer accepted it. No paper a person can read exists yet. On Sunday he announced the abc conjecture, another deep question about primes, and posted the statements without the proofs.

Plainly: no independent mathematician has yet worked through any of these arguments. Paul Wedrich of the University of Hamburg, who is reading the four-dimensional claim, told Nature, "We've just started to look at the details." None of the releases named an outside referee, the expert, usually unpaid, who reads a paper line by line before a journal accepts it.

Writing a proof used to be the expensive part. It is now the cheap part. Reading one still costs months of a specialist's attention.

Unread proofs do damage downstream. In two thousand one, the cryptographer Victor Shoup showed that the security proof behind a standard way of encrypting with RSA, a scheme called OAEP, had a gap. The proof had been accepted for seven years, and the scheme was already written into industry standards. Engineers build on proven results without re-checking them. That trust is what an unread proof spends.

The labs' answer is that machines can do the reading too. Google DeepMind has posted Lean versions of nearly twenty-eight thousand published papers, each marked as reviewed by an AI agent. That answer holds for the steps. It fails for the meaning. Lean confirms that a formal statement follows from formal definitions. If whoever turned the paper's words into Lean got the meaning wrong, the check passes and says nothing about the real problem. DeepMind admits as much: about eleven hundred of its entries say a published result is false, and DeepMind warns that many may be its own translation errors. OpenAI's Lean check covers one strange sphere, and not its bigger claim of infinitely many. And no checker flagged the result in the cold open. A person did.

So the labs should pay for the reading. They should not pay the readers directly. A referee paid by the company whose theorem is on trial has every reason to find it beautiful. The money should go into a fund the labs do not control, run by a body like the American Mathematical Society, which chooses the referees with no say from the labs and publishes their reports, good or bad.

Some mathematicians want the opposite. The Association for Human Mathematics, about a thousand members, urges colleagues to stop working with OpenAI. That withholds the one thing in short supply. The files are public either way.

Anthropic should go first, because its release was the weakest of the three. A list of statements with the proofs to follow is an announcement, and Anthropic should treat it as one.

A labeled guess: thirty percent that by the end of twenty twenty-seven, OpenAI, Google, or Anthropic funds independent refereeing it does not control. Until one does, checking moves at the speed of volunteers.

[[sting]]
## [ledger]
Elsewhere today.

Senator Elissa Slotkin of Michigan called for an immediate pause on building the most capable AI models and on selling the most capable chips to China, and told TIME she wants a tax on AI companies to help displaced workers. A pause has moved from open letters into a senator's platform.

YouTube will stop paying subscription revenue for music made entirely by AI, and will give artists a tool to flag imitations of their voices. A major platform has put a price on human authorship.

Pew Research finds seventy-seven percent of American adults see AI summaries at the top of search results at least sometimes, and fifteen percent get news from chatbots. For three in four adults, at least some of the time, the machine's summary comes before the source.

[[sting]]
## [close]
A proof nobody has read is a rumor with a certificate. This is Second Order.
[[sting:close]]
