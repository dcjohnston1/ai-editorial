# Research notes, practice 2026-12-28 (Monday, US Eastern)

Practice run. Not voiced. No ElevenLabs calls.

## Thesis
Medicare makes hospitals test the backup generator every month and never tells them to practice working without computers. AI attack
tools make that gap more dangerous. Medicare has the drill rule open for comment until January 11 and should fix it.

## Key facts (read directly unless marked)
- Orlando Health: select systems taken offline evening of Dec 20; 28 hospitals, 15 free-standing ERs (FL, AL, PR). Dec 24: "actively defending
  select systems against Artex, an AI-enabled hacking tool." Dec 26: believes it is contained; outside consultants must attest systems are clean before restoration planning.
  Not disclosed: entry point, ransom, whether data was taken, technical evidence for ARTEX. It has not called this ransomware.
  https://thenextweb.com/news/orlando-health-cyberattack-artex-ai-hospitals , https://chiefhealthcareexecutive.com/view/orlando-health-wrestles-with-cyberattack
- Carol Eaddy Langford turned away from a mammogram (Windermere, Wed Dec 23). Hospital had asked imaging patients for a paper copy of the order; hers was behind
  the portal that was down; portal said "maintenance". Hospital also said staff could call the doctor for a verbal order. WFTV:
  https://www.wftv.com/news/local/orlando-health-patients-turned-away-appointments-cyber-event-enters-third-day/APNVFDWGJZC4NAA2ZNBOSUON4Y/
- T.J. Bennett: wife Tammy, stage 4 cancer, four days to get an answer on pain medication. FOX 35:
  https://fox35orlando.com/news/orlando-health-cyberattack-disrupts-care-patient-claims-lawsuits-allege-data-theft
- FBI FLASH-20261113-001 (PDF read): ARTEX used since at least Aug 2026; "threat actors with minimal technical expertise"; some intrusions reach privileged access in under
  three hours; has no model of its own, integrates with outside models incl. Claude, GPT, DeepSeek; Chinese models most prevalent. https://www.ic3.gov/CSA/2026/261113.pdf
- 42 CFR 482.15 (current text read at ecfr.gov): two exercises a year. One full-scale or functional; the second may be a tabletop. No required hazard. (d)(2)(i)(B): a real
  emergency that activates the plan exempts the hospital from its next full exercise. (e): generator inspection and testing per NFPA 110.
- Monthly generator test, 30 minutes, at least 30% load: Minnesota Dept. of Health summary of NFPA 110 8.4.2 (via search) https://www.health.mn.gov/facilities/regulation/engineering/lscgensets24.pdf
- CMS guidance (Appendix Z, read) lists cyber-attacks as an example of a hazard, "interruptions in communication". No required cyber drill found.
- CMS-3484-P, CARE proposed rule, 91 FR 72634, Nov 10, 2026. Comments due Jan 11, 2027. Amends 482.15(e) and (h) only: newer fire codes, adds "install and maintain",
  "emergency power supply". Full text searched: zero uses of cyber, ransom, malware, downtime. https://www.govinfo.gov/content/pkg/FR-2026-11-10/pdf/2026-22812.pdf
- HIPAA Security Rule proposal (Jan 6, 2025): written procedures to restore critical systems within 72 hours of loss, 164.308(a)(13). Final action listed July 2027.
  https://www.govinfo.gov/content/pkg/FR-2025-01-06/pdf/2024-30983.pdf , https://policyandcompliance.com/articles/hipaa-security-rule-update-status/
- AHA, Feb 23, 2026: withdraw it; 72 hours "arbitrary", could require "hospitals to bring systems online before they can complete a full threat assessment"; opposes mandatory
  requirements on hospitals. https://www.aha.org/2026-02-23-aha-response-hhs-rfi-ai-health-care
- AHA and Joint Commission, May 4, 2026: voluntary program for outages of 30 days or longer.
  https://www.aha.org/news/headline/2026-05-04-aha-joint-commission-announce-cybersecurity-readiness-effort
- Neprash, McGlave, Nikpay, AEJ: Economic Policy, Feb 2026: ransomware raises in-hospital deaths 34 to 38% among (Medicare) patients already admitted. Ransomware only.
  https://www.aeaweb.org/articles?id=10.1257/pol.20240594
- Larsen, Fong, Wernz, Ratwani, JAMIA 2018 (read): 76 safety reports tied to computer downtime at one mid-Atlantic system; in 46% procedures were missing or not followed; 27.6% carried out
  successfully. "Few provider organizations practice their downtime procedures." https://pmc.ncbi.nlm.nih.gov/articles/PMC7647128
- KFF Health News, June 2024, Ascension: ICU nurse Lisa Watson, "My patient probably would have passed away had I not caught it." Ascension had said staff were trained.
  https://kffhealthnews.org/news/article/hospitals-cyberattacks-ascension-patient-care/
- S.3315: Senate Sept 30; House held at desk since Oct 5; no House vote found as of Dec 17. Grants, no set amount. Dies Jan 3 when this Congress ends.

## Limits
- No study found that proves outage drills save lives. No source found says whether Orlando Health had drilled for this. The script says both.

## Ledger sources
- Chips: Trump will let the bill become law unsigned. https://www.cnbc.com/2026/12/27/trump-chip-export-control-bill.html
- Malicious agent skills, AIR Security: https://www.air.security/ (seen via search; the firm sells defenses)

## Rest of the sweep (not used)
Models: Nvidia says it will compete in frontier models (No Priors, Dec 22). DeepSeek image search. Money and chips: SK hynix HBM4E. Energy: PJM (aired Friday). Policy: Colorado SB 26-189,
New York RAISE, Washington and Colorado chatbot laws start Jan 1; xAI's challenge to Colorado not resolved in what I found. China data rules. Safety: critique of OpenAI's EIM-1 account;
deleted post by an Anthropic engineer. Labor: Revelio data center postings up 65%. Research: Mercor captions study. Not reached: X directly, transcripts, orlandohealth.com/updates (blocked), axios.

## Added during revision
- AMC PSO (Harvard's Risk Management Foundation), "Patient Safety Guidance for EHR Downtime", 2017 (PDF read): unlabeled blood tubes after a planned downtime, result on the wrong patient,
  "This kind of thing is bound to happen when the computer goes down!"; pharmacist whose backup computer had no access to lab results, "lesson learned through downtime drills".
  https://myflsip.org/wp-content/uploads/2019/11/AMC-PSO-EHR-Downtime.pdf
- Hennepin Healthcare has a monthly planned downtime (KLAS case study, via search): https://klasresearch.com/archcollaborative/casestudy/monthly-well-planned-instances-of-downtime-for-reducing-unplanned-outages/481
- Working-paper version of the mortality study: rise of 0.77 to 1.2 percentage points on a base of 3.4 to 3.7% (PDF read, DePaul copy).
- Enforcement: 42 CFR 488.28 (plan of correction), 489.53 (termination), read at ecfr.gov.
- Critical access hospitals (25 beds or fewer): Medicare pays about 101% of its share of reasonable costs, before budget cuts (MedPAC Payment Basics 2026, CMS MLN006400, via search).
- Password stealer in the earlier batch of malicious skills: JFrog, Dec 21, via https://thehackernews.com/2026/12/nearly-5000-fake-ai-agent-skills-flood.html (seen via search)
