# Research notes, practice 2027-01-01 (Friday, US Eastern, New Year's Day)

Practice run. Not voiced. No ElevenLabs calls. Rulebook: `main` at 51f4329. No open pull requests, letters, issues or waiting comments at the start.
The session had no `add_repo` tool. The push test on this branch worked at the start.

## Thesis
New state laws starting today say AI cannot deny a medical claim without a clinician. They bind insurance companies. About seven in ten workers with job-based coverage are in plans their employer pays for, where the
insurer on the card is only the administrator, and state law generally does not reach. The employer wrote that contract. It can write the same rule in, and should.

## Key facts (read directly unless marked)
- Colorado HB26-1139, Chapter 325, effective Jan 1, 2027 (session law PDF read). Binds a "carrier", and a pharmacy benefit manager or review organization only when it works "on behalf of the carrier". A carrier's medical
  necessity denial "shall not be issued solely on the output of an artificial intelligence system without human review and approval of the denial by a licensed clinician, licensed physician, or other regulated
  professional". https://leg.colorado.gov/bills/hb26-1139
- KFF Employer Health Benefits Survey 2026, summary PDF read: "Seventy-one percent of covered workers, including 25% ... at smaller firms and 85% at larger firms, are enrolled in plans that are self-funded."
  https://files.kff.org/attachment/Employer-Health-Benefits-Survey-2026-Annual-Survey-Summary-of-Findings.pdf
- KFF, regulation of AI in claims review, 2026 (read): ERISA "would likely preempt state AI laws that relate to the claims review process"; what "full and fair" review means with AI "is yet to be interpreted through
  guidance or updated regulation"; insurers' voluntary 2025 pledge covers prior authorization denials.
  https://www.kff.org/patient-consumer-protections/regulation-of-ai-in-prior-authorization-and-claims-review-a-look-at-federal-and-state-consumer-protections/
- MRIoA roundtable on 2027 laws (read): state laws generally do not apply to ERISA self-funded plans; five states have AI laws starting January 1. https://www.mrioa.com/what-2027-state-laws-mean-for-ai-pa-and-reviewers/
- Su v. UMR, W.D. Wis., filed July 31, 2023 (complaint PDF read): UMR, owned by UnitedHealth, administered at least 2,136 self-funded plans. For about 371 of them it used a diagnosis code list for emergency room claims.
  If no code was on the list "UMR denies the claim", and it "considers no additional information and conducts no further analysis or review of the claim before the initial denial". It relied solely on the "diagnosis at
  the end of treatment". The plans "do not see the T10 or T11 List". Separately it "simply denied all claims" for urine drug screens for a period. Allegations, not findings.
  https://www.dol.gov/sites/dolgov/files/OPA/news%20releases/23-1721-CHI%20UMR%20ECF%201%20-%20Complaint.pdf
- Settled for at least $20.25 million, court approval reported March 20, 2025 (Bloomberg Law, Star Tribune, via search). UnitedHealthcare: it concerned processes "no longer in place". Not described as AI.
- ProPublica and The Capitol Forum, March 25, 2023 (read): Cigna doctors signed batches of denials flagged by software, 1.2 seconds a case on average over two months in 2022. Cigna called the reporting "biased and
  incomplete". Alan Muney, former Cigna executive who built the system: for lower-dollar claims review "costs more ... than it does to just pay for it".
  https://www.propublica.org/article/cigna-pxdx-medical-health-insurance-rejection-claims
- S. 6062, Doctors Not AI Act, Curtis and Kaine, Dec 17, 2026 (text read): covers group health plans through ERISA too; licensed professional, independent evaluation, no presumption that AI output is valid, notice that AI
  was used and the name of the professional. Referred to committee. Dies when the 119th Congress ends, Sunday Jan 3. https://www.govinfo.gov/content/pkg/BILLS-119s6062is/html/BILLS-119s6062is.htm
- 29 CFR 2560.503-1 (read at Cornell): on appeal the plan must consult a health care professional who was not part of the first decision. Nothing found requiring one at the first denial. Denial notice must give or offer
  any internal rule relied on. https://www.law.cornell.edu/cfr/text/29/2560.503-1
- NBC News (read): in self-funded plans "decisions about what is or isn't covered ultimately rest with your employer"; you can take a denial to HR; no guarantee.
  https://nbcnews.com/health/health-care/prior-authorization-denied-health-insurance-fight-back-rcna226372
- Anthropic: Claude for Healthcare (Jan 2026) is sold to "payers" too, with prior authorization review. Usage policy needs a qualified professional to review. https://www.anthropic.com/news/healthcare-life-sciences

## Limits
- No source found says how often AI issues a denial alone, in either kind of plan. UMR's complaint and the Cigna story concern older, rule-based software.
- KFF's 71% counts public and private employers. State law can reach some public employers' plans.
- KFF says "likely preempt". No court ruling on these new laws was found.

## Ledger sources
- Export Controls Modernization Act, law on Jan 1 unsigned: https://www.cbsnews.com/news/trump-chip-law-export-controls-modernization-act/
- Anthropic and Sift, Dec 31: https://www.benzinga.com/markets/tech/26/01/64547316/anthropic-admits-claude-chats-location-data-shared-outside-firm-2-years and other outlets via search. Anthropic's own page not read.

## Rest of the sweep (not used)
Models: Grok 5 beta; River-1-Base; Xing4.1-Flash weights trained on Ascend chips. Safety: six labs' Dec 31 deadline to hire outside auditors, no reliable report of names. Courts: China's top court says an inventor must be
human. Policy: Illinois, New York, California laws today; California companion-chatbot toy ban. Privacy: Codex uploading code changes. Money: Manifold AI raise. Energy: orbital data center clearance at FCC. Labor: nothing new.
Not reached: X directly, podcast transcripts.

## Added during revision
- Nick van Terheyden, Maryland, plan at work "managed by Cigna": $350 vitamin D test (fall 2021) denied as not medically necessary although it confirmed the deficiency; internal appeal lost in April 2022; outside reviewer
  sided with him in late June, seven months after the test; Cigna paid. ProPublica does not say whether his employer's plan was self-funded. Same ProPublica article.
- NAIC survey, 93 insurers in 16 states: 84% use AI or machine learning for a broad range of tasks, such as utilization management and prior authorization (read in KFF's analysis, not at NAIC).
- KFF: employers as fiduciaries must act in enrollees' interest and monitor vendors; rarely enforced.
- "Contracts usually change at renewal" and "some clinics would pad small bills" are general reasoning, not sourced facts.
