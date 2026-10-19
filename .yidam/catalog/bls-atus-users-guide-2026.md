---
name: "BLS — American Time Use Survey User's Guide: Understanding ATUS 2003 to 2025 (September 2026)"
description: "The ATUS User's Guide. Read for the diary day, the weight to use by year, the participation-rate estimator (chapter 7), and Appendix H, the bridge from published activity categories to six-digit lexicon codes. PDF parsed directly."
type: document
obtained: true
retrieved: 2026-10-19
location:
  - kind: url
    value: https://www.bls.gov/tus/atususersguide.pdf
    description: guide PDF, taken through a page fetch and its text extracted
---

U.S. Bureau of Labor Statistics, *American Time Use Survey User's Guide: Understanding ATUS
2003 to 2025*, September 2026.

**Diary day**, chapter 2: the diary collects "a detailed account of the respondent's
activities, starting at 4 a.m. the previous day and ending at 4 a.m. on the interview day".
For most activities the interviewer also asks "where the activity took place".

**Weights**, chapter 7, "Combining ATUS single-year data files": "2021 and later: use
TUFINLWGT". The sample is about 25 percent on each weekend day and 10 percent on each
weekday, and "The weights (variable TUFINLWGT) were constructed so that each day of the
week is correctly represented for the sample month (in 2003 and 2004) or the sample quarter
(in 2005 and later)." A tabulation weighted by TUFINLWGT is therefore an average over all
days of the week.

**Estimator**, chapter 7: "Daily participation rates. Pj, the percentage of the population
engaging in activity j on an average day, is computed using Pj = Σ fwgtᵢ Iᵢⱼ / Σ fwgtᵢ",
where fwgtᵢ is respondent i's final weight. The guide gives no separate formula for the
time-of-day table (A-3).

**Appendix H**, "Bridge between published activity categories and ATUS coding lexicon
activity categories". The 2008–2019 and 2021–2025 codes for the five A-3 categories read
here are:
- Working and work-related activities: 05 and 1805, travel related to work.
- Purchasing goods and services: 07, 08, 09, 1001, 100304, 100399, 1004, 1099, and travel
  1807, 1808, 1809, 181001 and 181099.
- Educational activities: 06 and 1806.
- Leisure and sports: 12, 13, and travel 1812 and 1813.
- Sleeping: 0101.

Tier-1 code 10 is split between purchasing (government services) and organizational,
civic and religious activities (1002, civic obligations). Mail and e-mail, 020903 and
020904, sit under telephone calls rather than household activities.
