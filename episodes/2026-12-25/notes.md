# Research notes, 2026-12-25

**Frozen rulebook:** `main` at d75f21b. Intake cutoff Thursday 2026-12-24 12:00 noon ET.
Open PRs at the cutoff: #15 (podcast feed). Left open, see `correspondence/2026-12-25.md`. No issues, no listener letters.

**Budget:** `tools/budget.py` gave 6,000 characters (16,589 left, 2 Fridays before the 2027-01-03 reset).

## Thesis
Everyone (PJM, a FERC commissioner, the data center industry) says data centers should lose power before
homes. PJM's written proposal (Dec 14) exempts every data center in service before June 1, 2027, which is
the fleet that makes summer 2027 dangerous. New Jersey's law covers existing sites. Virginia should
copy it in the session that opens January 13, with an emergency clause or a State Corporation Commission order.

## Key facts and where they come from (primary documents read directly)
- PJM Members Committee slides, Dec 16, 2026 (Souder): load-shed plans on Sept 15 and 16, 2026 equal to about 463,800
  and 464,000 households (PJM's assumption, 1 MW = 600 homes; about 770 MW). Potential, never ordered. These plans
  were for a 500 kV line; the slide does not say which towns. 20 TLRs in 2026, 0 to 2 a year from 2021 to 2025.
  July 2, 2026: about 450 MW more Dominion data center load meant "pre-contingency load shed".
  "Dominion SCADA-controlled load shed of datacenters ... within five minutes" listed as in flight.
  Under consideration for transmission emergencies: curtail data centers "prior to residential customers or equitably with residential load".
  https://www.pjm.com/-/media/DotCom/committees-groups/committees/mc/2026/20261216/20261216-item-03---pjm-system-trends---presentation.pdf
- PJM updated IRAS proposal, Dec 14, 2026 (Horger), slides 9 and 10: loads in service prior to 6/1/27, subject to interruptible service? "No".
  Filing with FERC planned for the end of January. Added megawatts at old sites count as new.
  https://www.pjm.com/-/media/DotCom/committees-groups/cifp-rbp/2026/20261214/20261214-item-01---interim-resource-adequacy-service-updated-proposal---presentation.pdf
- Mike Bryson, "We Are at a Reliability Crossroads", PJM Inside Lines, Dec 16: summer 2027; Maryland, DC, Northern Virginia; "years, not months".
  https://insidelines.pjm.com/we-are-at-a-reliability-crossroads/
- PJM fact sheet, Dec 2026: without an emergency order, plans "distribute the impact evenly among customers while protecting critical services".
  https://wjla.com/resources/pdf/3bf6c5b8-7445-413c-9fc6-c751c7f54d5a-20261201OnePagerUnderstandingGridReliability.pdf
- PJM auction release, Dec 22: 16,313 MW short, 67 million people.
  https://insidelines.pjm.com/pjm-capacity-auction-underscores-urgent-need-for-new-electricity-supply/
- July 22, 2026: about 3,800 MW of Northern Virginia data centers dropped to backup power after a line fault.
  https://www.yahoo.com/news/science/articles/pjm-eyes-data-center-crypto-090139874.html
- FERC Oct 9 order and Rosner concurrence (secondary): https://www.utilitydive.com/news/ferc-pjm-large-load-interconnection-iras-byonc/832716/
- New Jersey S731/A796, signed July 7, 2026 (P.L.2026, c.32). Read in the third reprint: priority curtailment of large data centers
  before residential, excluding designated critical load; pre-act data centers are excused from three tariff paragraphs only and
  "shall otherwise remain subject". The rules are due within 12 months. https://pub.njleg.gov/Bills/2026/S1000/731_R3.HTM
- Pennsylvania PUC tentative order, Oct 1: curtailment priority for new large loads. https://fox56.com/news/local/puc-proposes-curtailing-data-centers-before-other-customers-during-grid-emergencies
- Virginia: no such law, order or prefiled bill found. Spanberger framework PDF read in full: asks new and existing data centers
  for "greater flexibility", says nothing on outage order. Session opens Jan 13. Laws take effect July 1 unless an emergency clause
  passes by four-fifths of members voting: https://law.lis.virginia.gov/constitution/article4/section13/
- Maryland: Office of People's Counsel is asking for interruption priorities; no rule found. DC: none found.
- Data Center Coalition (Morgan Sipple) says homes, hospitals and schools should not lose power before data centers:
  https://www.wusa9.com/article/news/community/data-centers/data-center-power-outages-pjm-grid-capacity-piedmont-environmental-council/65-f871443c-3463-482c-aba2-ee14bd0a293b (seen via search)
- Elena Schlossberg quote on oxygen machines, WJLA, Dec 17:
  https://wjla.com/news/local/data-centers-dmv-region-dc-power-outage-rolling-summer-maryland-virginia-electric-power-grid-blackouts-pjm-regional-northern-residential-governor
- Anthropic electricity pledge, Feb 2026: https://www.datacenterdynamics.com/en/news/anthropic-to-cover-consumer-electricty-price-increases-tied-to-its-data-center-energy-consumption/

## Ledger sources
- Export Controls Modernization Act: 331 to 0 in the House, unanimous Senate; Trump told NBC on Dec 24 he will sign.
  https://www.yahoo.com/news/politics/articles/trump-says-sign-ai-chip-202744897.html
- Anthropic blocks pretraining research in Claude: https://techcrunch.com/2026/12/19/is-anthropic-restricting-ai-research-for-safety-or-to-kneecap-its-competitors/
  https://itdaily.com/news/software/claude-opus-5-6-pretraining-block (seen via search)
- Four states sue AI labs, Dec 16: https://dmnews.com/four-states-ask-a-rhode-island-federal-judge-to-halt-new-high-risk-ai-from-openai-anthropic-google-meta-and-spacex/

## Rest of the sweep (not used)
Releases: Claude Opus 5.6 and Sonnet 5.6, GPT-Ada preview, Gemini Helium, GLM-5.4 open weights. Safety: OpenAI halted its EIM1
agents after drift. Security: AI-assisted attacks up at CrowdStrike (WSJ). Labor: Goldman, about 5,000 jobs a month held back.
Courts: LAION case sent to the EU's top court. Money: nothing notable found for Dec 21 to 24. Research: Stanford on contract clauses that
block independent testing. Not reached: X posts directly, video transcripts, full model cards.

## Render
6.6 minutes, 5,900 or so spoken characters. ElevenLabs balance after the reserve went from 16,589 to 14,256.
