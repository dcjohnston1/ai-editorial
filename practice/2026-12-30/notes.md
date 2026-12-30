# Research notes, practice 2026-12-30 (Wednesday, US Eastern)

Practice run. Not voiced. No ElevenLabs calls. Rulebook: `main` at 1b385ec. No open pull requests or waiting comments at the start.

## Thesis
New York's AI safety law starts Friday, January 1. Like California's, it makes a company report the theft of a model's weights only if the theft ends in death or injury. The version New York's legislature
passed in 2025 counted theft itself. The law's new office has rulemaking power and should put theft back in.

## Key facts (read directly unless marked)
- Alphabet Form 8-K, Item 1.05, signed Dec 29, 2026: intrusion Dec 24 and 25 into "a standalone cloud testing environment hosting Gemini models", employee credential vulnerability, copies of code from
  Gemini 4 Hydrogen and Gemini 4 Carbon; no signs of tampering, insider, or access to customer, user or training data; law enforcement engaged. Does not mention weights.
  https://www.sec.gov/Archives/edgar/data/0001652044/000165204426000091/goog-20261224.htm
- Google post (Heather Adkins, Chris Betz), same facts, no mention of weights:
  https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/
- FT (via The Decoder, Decrypt): FBI investigating; a person familiar said recreating either model from the code alone would be hard. FBI neither confirms nor denies.
  https://the-decoder.com/alphabet-calls-the-gemini-code-theft-material-but-wont-say-whether-model-weights-were-stolen-too/ ,
  https://decrypt.co/385781/fbi-investigates-hack-stole-code-google-most-powerful-ai-model
- ABC Australia, Dec 30: Toby Walsh (UNSW) thinks it "highly likely" weights went; that is his guess. Google contacted for comment.
  https://www.abc.net.au/news/2026-12-30/stolen-google-gemini-ai-hydrogen-carbon-codes-warning/107545856
- Gemini 4 Carbon Safety & Security Report, Nov 2026 (PDF read): "We cannot rule out that Gemini 4 Carbon without out-of-model mitigations reaches the cybersecurity CCL", defined as uplift with "high impact
  cyber attacks for additional expected harm at severe scale". Carried forward from Argon. With safeguards, Google assesses risk below the line.
  https://storage.googleapis.com/deepmind-media/gemini/gemini_4_carbon_safety_report.pdf
- New York S.8828, Chapter 96 of 2026, signed March 27, 2026 (bill PDF read): section 1420(4)(a) "unauthorized access to, modification of, or exfiltration of, the model weights of a frontier model that results in
  death or bodily injury". 72 hours. Reports exempt from public records law (1422(6)). Office may pass reports to other agencies (1422(5)). Section 1429: rulemaking; "may consider additional reporting or
  publication requirements for information to facilitate safety and transparency". Effective Jan 1, 2027. https://legislation.nysenate.gov/pdf/bills/2025/S8828
- As passed by the legislature, S.6953-B (PDF read): "safety incident" included "Theft, misappropriation, malicious use, inadvertent release, unauthorized access, or escape of the model weights", when it "provides
  demonstrable evidence of an increased risk of critical harm". 72 hours. https://legislation.nysenate.gov/pdf/bills/2025/S6953B
- California SB 53, Business and Professions Code 22757.11: same injury condition. 15 days. In force since Jan 1, 2026. https://california.public.law/codes/business_and_professions_code_section_22757.11
- San Francisco Public Press, Jason Winshell, March 10, 2026: first found by me reporting this change; Gounardes said the governor's office insisted on California's approach; his spokesman Billy Richling said theft was
  "enough of a red flag". https://www.sfpublicpress.org/following-californias-lead-new-york-says-ai-companies-need-not-warn-regulators-of-safety-risks/
- Carnegie, Feb 5, 2026: Hochul gave no public explanation; new office can create transparency requirements by regulation. https://carnegieendowment.org/emissary/2026/02/ai-state-law-new-york-raise-act-california-sb53
- DFS press release, Sept 21, 2026: office named DIGIT, inside Department of Financial Services; acting superintendent Kaitlin Asrow; Marc Gilman deputy director, first full-time hire; Bores: "now is exactly the moment for
  DIGIT to use those tools". https://www.dfs.ny.gov/reports_and_publications/press_releases/pr20260921
- 23 NYCRR 500.17: banks and insurers licensed by the same department report a cybersecurity incident within 72 hours. https://www.law.cornell.edu/regulations/new-york/23-NYCRR-500.17
- EU Code of Practice, Safety and Security chapter, Measure 9.3 (read): serious cybersecurity breach including exfiltration of weights, initial report within five days, to the EU AI Office. Google, OpenAI and Anthropic
  signed the code in 2025 (via search). Whether Google reported this one is not known. https://code-of-practice.ai/?section=safety-security
- Caixin, Dec 26, via Reuters pickup: AI-assisted attackers breached settlement accounts at 50+ Chinese payment firms the night of Dec 24; one firm lost several million yuan. No link to Google reported.
  https://tribune.com.pk/story/2647647/ai-powered-hack-hits-over-50-chinese-payment-firms-caixin-reports
- Anthropic endorsed SB 53 (Jack Clark, X, Sept 2025) and expressed support for RAISE (via search). Anthropic is listed on Nasdaq since Nov 19, 2026. OpenAI is still private (via search).
- Boreali v. Axelrod (1987): New York courts strike rules that make policy the legislature declined to make (via search).
- H.R. 9477, June 2026, would count theft or attempted theft of weights; not passed (via search).

## Limits
- Google has not said weights were taken. It has not said they were not.
- "Code" alone would not have triggered either New York version.

## Ledger sources
- OpenAI: FT, Dec 28, via https://www.dataforge.co.nz/insights/daily-ai-news/2026-12-30/ and search results; the FT article was not read.
- Hearing: https://democrats-energycommerce.house.gov/media/press-releases/pallone-announces-ai-ceos-hearing ; names via NBC and Bloomberg headlines.
- Anthropic desktop test: https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude

## Rest of the sweep (not used)
Models: Sand AI MAGI-2 weights; Google limits Gemini on breaking encryption. Chips: Moore Threads S6000; Singapore charges Megaspeed; chip export bill becomes law unsigned. Energy: New Mexico court halts bonds for a Google
project; New York data center moratorium. Policy: China draft AI law; about 40 to 55 state AI laws start January 1. Money: Oracle loan for OpenAI chips; Robbyant raise. Research: Thinking Machines on reward seeking. Labor:
Alexandr Wang recording. Security: Amazon Health AI; Mistral. Not reached: X directly, podcast transcripts.
