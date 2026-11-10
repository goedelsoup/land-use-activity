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
2003 to 2025*, September 2026. Re-read on 2026-11-10 from the same September 2026 edition
(sha256 3d06f9f8285cd65325b7d460bb6021c27f31871926df5a6cd68988edebe7c90e, 1,111,540 bytes)
for the universe, mode, response rates, travel coding and pre-2021 weights below.

**Diary day**, chapter 2: the diary collects "a detailed account of the respondent's
activities, starting at 4 a.m. the previous day and ending at 4 a.m. on the interview day".
For most activities the interviewer also asks "where the activity took place".

**Universe**, §3 (p. 11): "An eligible person is a civilian household member at least 15
years of age."

**Mode**, §4.2 (p. 15): "All ATUS data are collected using computer-assisted telephone
interviewing (CATI)." No other mode is described for any year.

**Response rates**, Table 3.3 (p. 14): 45.6 percent in 2017 and 35.8 percent in 2022, among
57.8 in 2003 and 25.7 in 2025. Footnote 9: collection was suspended "in mid-March until
mid-May 2020".

**Travel**, chapter 5, Exhibit 5.1 (pp. 24–25): "the ATUS activity coding lexicon only
allows one purpose to be assigned to each episode of travel. In most cases, this purpose is
determined by the activity that immediately follows the travel activity." Homebound travel
takes the purpose of the activity before it. In the guide's trip-chaining example, a drive
to work with stops for gas and breakfast is three travel episodes, and the coding rules give
the same three whether the respondent reported each leg or not.

**Weights**, chapter 7 (p. 39), "Combining ATUS single-year data files": "2006 through
2019: use TUFINLWGT", "2020: use TU20FWGT", "2021 and later: use TUFINLWGT". The sample is about 25 percent on each weekend day and 10 percent on each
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
