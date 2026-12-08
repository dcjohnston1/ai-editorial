# Practice 2026-12-08 (Tuesday): research notes

Rulebook: main at debc87c. Budget: `tools/budget.py` calls the ElevenLabs API, which practice may not
do, so no budget was run. Target was the usual 800 to 1,000 spoken words.

## Sweep (aggregators first, then primary or near-primary sources)
- The Neuron, Dec 8: https://www.theneuron.ai/digest/everything-that-happened-in-ai-today-december-8-2026/
- The Neuron, Dec 7: https://www.theneuron.ai/digest/everything-that-happened-in-ai-today-december-7-2026/
- ai.info Daily, Dec 8: https://ai.info/daily/2026-12-08
- AI Weekly, Dec 5: https://aiweekly.co/ai-news-today/edition/2026-12-05

By the checklist:
- **Labs and models:** Google Gemini 4 Live (Dec 2). Rumors only on next OpenAI and Anthropic models; not used.
  Cohere Transcribe 2 and Nano, Apache 2.0 (TechCrunch, Dec 7). inclusionAI Ling-3.2-flash weights.
- **Chips, compute, export controls:** Commerce interim rule (Nov 16) licenses chips going to data centers that could
  serve China remotely; 12 million TPP threshold, about 750 H100s. https://techcrunch.com/2026/11/16/us-tightens-ai-chip-export-controls-to-deter-chinese-companies-from-accessing-compute-remotely/
  UK £146.8M advance purchase from Fractile, OLIX, Lumai. China Telecom Hong Kong AI data center, over 100 MW.
- **Policy:** Sen. Elissa Slotkin calls for an immediate pause on frontier AI, data center construction, and top-chip
  sales to China; told TIME she wants a tax on AI firms for displaced workers (ai.info, citing her office).
  ITI proposes a federal frontier AI safety law that would preempt states (Dec 7). UK AISI review on AI persuasion.
  Ireland DPC: firms commit not to train on private messages accessed through agents.
- **Money:** DatologyAI $100M Series B at $1B. Kora Security $20M seed. WPP Media: ad growth 11% in 2026, credits AI;
  generative search ads $9.8B (2026) to $22.9B (2027). Unverified digest items on Anthropic IPO and Nvidia 10-Q
  delay: not used.
- **Research / math (the thesis):** see below. ARC Prize 2026: four teams above 85% on ARC-AGI-2 private set.
  Meta FAIR Mini-Frontier-Lab: best agent hit expert target on 3.4% of tasks.
- **Adoption and labor:** Pew: 15% of US adults get news from AI chatbots at least sometimes; 77% see AI search
  summaries at least sometimes. YouTube stops subscription payouts for fully AI-made music, adds voice-imitation
  takedown tool (TechCrunch, Dec 5): https://techcrunch.com/2026/12/05/youtube-says-its-cutting-off-fully-ai-tracks-from-subscription-payouts/
- **Safety and security:** FBI warning that attackers use AI agents to automate intrusions (Dec 6). Silverfort: agent
  compromised a lab domain in a median under 12 minutes.
- **Open weights:** OpenEuroLLM Prelude 9B fully open; Spirit v1.8 robotics; Amazon Chronos-3.

## Thesis material: proofs outrun readers
- **OpenAI 4D Poincaré.** Dec 4: six manuscripts + Lean formalization in OpenAI's public math repo claiming infinitely
  many exotic four-spheres, disproving the smooth 4D Poincaré conjecture. Credited to "OpenAI". Repo calls them
  "raw research data". Paul Wedrich (Hamburg) via Nature: one proposed proof appeared to pass a Lean check; "We've just
  started to look at the details." Ciprian Manolescu (Stanford) excited; builds partly on his work. Lean covers
  existence of an exotic sphere, not "infinitely many". Nature reports Levent Alpöge (Anthropic) reached similar
  results and chose not to post.
  https://thenextweb.com/news/openai-smooth-4d-poincare-conjecture-disproof
  https://ceoeconomy.com/article/openai-ai-claims-disproof-smooth-4d-poincare-conjecture
  Nature (paywalled, not read directly): https://www.nature.com/articles/d41586-026-03994-0
- **Hidden circuit bound.** Late Nov, OpenAI preprint "The matrix multiplication exponent is nine fourths". Inside it,
  a superlinear Boolean-circuit lower bound for element distinctness, a barrier since the early 1970s. Or Zamir (Tel
  Aviv) flagged it on X hours after release; Ryan Williams (MIT): linear barrier "essentially a black hole for
  research since the early 1970s". OpenAI's release did not flag it; no comment. Researchers call the paper long and
  hard to read. OpenAI withdrew three manuscripts in October after a sign error. New Scientist story Dec 4 (not read
  directly).
  https://productwatch.io/stories/openai-s-matrix-multiplication-paper-accidentally-solved-a-harder-50-year-old-problem
  https://aiweekly.co/alerts/zamir-and-williams-find-openai-proof-hides-1970s-circuit-bound
- **Alpöge (Anthropic).** Nov 20: claimed proof of the extended Riemann hypothesis with Claude, ~175,000 Lean files;
  Andrew Sutherland's verification log (Nov 27) reports clean compile, standard axioms only; no human-readable paper.
  Dec 7 on X: abc conjecture and more with an anonymous colleague, "heavily heavily using Claude"; only statements
  released; proofs "will be out soon". Anthropic has not commented.
  https://i10x.ai/news/abc-conjecture-proof-claim-claude-levent-alpoge-what-is-out
- **DeepMind Formal Papers.** Repo released ~Dec 2, no blog post. 27,939 Lean 4 formalizations of published papers,
  27,286 credit Gemini 4. All "agent-reviewed"; author-endorsement field "not-contacted" in all 27,939. 1,109 (4.0%)
  have a "Refuted Key Results" section; DeepMind cautions these may be translation errors or hidden assumptions.
  https://emergent.sh/news/deepmind-formal-papers-27-939-lean-proofs
- **Rate.** djbinder (Damon Binder), "quantifying the mathocalypse", LessWrong, Dec 2: 32 of the top 100 open problems
  (ranked by zbMATH mentions) resolved in the last six months, more than 1992 to 2025 combined; previous single-year
  record four. ~$100 compute vs ~$30,000 of mathematician time; author notes not like-for-like since human papers
  explain. https://www.lesswrong.com/posts/SXH88HHG4kcSdAe3J/quantifying-the-mathocalypse
- **Backlash.** Association for Human Mathematics: statement Oct 7 urging mathematicians to stop working with OpenAI;
  reported ~1,008 members, 654 pledge AI-free research (numbers from different dates).
  https://the-decoder.com/some-mathematicians-call-for-openai-boycott-after-ai-generated-proofs-flood-their-field/
  https://magica.com/news/human-mathematics-association-passes-1000-members-ai-commitments

Unconfirmed in primary sources by me: the New Scientist and Nature texts themselves (paywalled). Quotes are as
relayed by secondary coverage; the script attributes them to the original outlet.

## Added during revision
- Victor Shoup, "OAEP Reconsidered" (CRYPTO 2001) found a gap in the 1994 Bellare-Rogaway security proof for
  RSA-OAEP, by then in PKCS #1 v2 and IEEE P1363. Used in draft 3 only (from background knowledge; a refereed,
  widely read proof, as review 3 pointed out). https://link.springer.com/chapter/10.1007/3-540-44647-8_15
