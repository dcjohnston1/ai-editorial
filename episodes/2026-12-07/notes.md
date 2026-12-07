# Research notes, 2026-12-07 (special early episode)

Commissioned by DJ on 2026-12-07 as a full episode ahead of the first Friday run.

## Thesis
AI has moved frontier cryptanalysis inside a few labs and, via the NSA's requests, toward a clearance
system. The public is asked to migrate to post-quantum standards on trust, without open AI-driven
testing of those standards. Recommend a NIST-run, publish-by-default program for testing the new math.

## Main story: AI-found cryptography weaknesses
- Joint OpenAI and Anthropic statement, Sat 2026-12-05: separate discoveries while testing unreleased
  models; flaws "always existed"; not an immediate threat; do not affect NIST PQC standards; unrelated
  to Anthropic's lattice papers; no algorithm named; methods and timelines withheld; own PQC migration
  by H1 2027. https://thenextweb.com/news/openai-anthropic-cryptography-weaknesses-joint-statement
  https://www.infosecurity-magazine.com/news/openai-anthropic-crypto-weaknesses/
- NSA advisory 2026-12-02: national security systems to move to PQC immediately, citing AI company
  discoveries. NIST 2026-12-03: "remains confident" in its PQC standards. (Infosecurity, above)
- NYT (2026-12-03, via TNW): NSA asked the labs to pause crypto research; further work kept with a
  small team coordinating with the agency. NSA ran its own AI-driven stress tests.
- Reuters (via Risky Bulletin): NSA weighing security clearances for lab crypto staff and a right of
  first look. Axios (via Risky Bulletin): NSA told Anthropic, Google, OpenAI to stop crypto work.
  https://news.risky.biz/risky-bulletin-ai-labs-broke-p256-cryptography-because-tech-firms-are-rushing-to-drop-it/
- Chrome distrusts P-256 CA keys from 2027-03-15 (announced 12-03); Edge follows; Firefox prefers
  P-384; Let's Encrypt to P-384 by early Feb; OpenSSH 10.7 defaults to P-384; Cloudflare PQC by end 2027.
  CTLogs: more than a quarter of TLS certs issued in November use P-256 (via Risky Bulletin).
- P-256 link is unconfirmed: Schneier relays an unnamed source; Valsorda reads the NSA guide that way.
- Skeptics: Rob Joyce ("strategic call to arms," not a tactical emergency); Zeynep Tufekci ("fake" freakout).
- UK NCSC CTO Ollie Whitehouse: "that discovery is valid," no immediate threat.
- Background: NIST P-curves' seeds came from NSA without explanation; Dual_EC_DRBG (SP 800-90A) used
  points on NIST curves and is widely believed backdoored (2013 Snowden reporting).

## Ledger
- Huang testimony, Senate Banking, 2026-12-03; said under oath chips were diverted into China (Bloomberg);
  Megaspeed (Singapore) servers with Blackwells (NYT). Lutnick before the committee 2026-12-17.
  https://www.cnbc.com/2026/12/03/nvidia-ceo-jensen-huang-testimony-live-updates.html
  https://www.euronews.com/2026/12/04/are-nvidias-ai-chips-still-reaching-china-what-jensen-huangs-admission-shows
- EU preparing AI Act proceedings vs Anthropic and OpenAI over summer agent escapes (Bloomberg 12-04).
  https://www.bloomberg.com/news/articles/2026-12-04/anthropic-openai-face-formal-eu-probes-over-ai-agent-escapes
- Goldman AI Adoption Tracker: 208,000 AI-attributed layoffs (May 2023 to Oct) vs 319,000 above-trend
  data-center construction jobs; November payrolls -6,000; business AI use 25.0%.
  https://fortune.com/2026/12/04/goldman-sachs-ai-layoffs-data-center-construction-jobs-adoption-tracker/

## Also scanned, not used
- EU AI Act nudification and CSAM prohibitions from 2026-12-02; 17 member states lag on enforcement.
- Model releases: Qwen4 35B A3B (12-04), DeepSeek V4.1 Flash, GLM-5.4, Molmo 3, Google CellGemma.
- Anthropic Mythos 5.2 restricted; Fable 5.2 generally available.
- Power: SpaceX 6GW Arizona campus on interruptible power; Hut 8 $7.2B lease; Google $17B Georgia campus.
- Cognition raise reported at $78B valuation (single source).
- Security note: several news sites (SecurityWeek, TechCrunch) blocked automated fetching; used other outlets.
