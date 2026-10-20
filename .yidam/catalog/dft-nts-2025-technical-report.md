---
name: "DfT National Travel Survey 2025: Technical report"
description: "The NTS 2025 technical report, published as an HTML book. Read for how travel weeks are allocated to months (chapter 4) and how the travel data are weighted (chapter 6). Neither says how the per-month trip tables handle month length. Both pages downloaded and hashed."
type: report
obtained: true
retrieved: 2026-10-20
location:
  - kind: url
    value: https://department-for-transport.github.io/NTS_Technical_Report_2025/chapter4.html
    description: chapter 4, fieldwork, downloaded
  - kind: url
    value: https://department-for-transport.github.io/NTS_Technical_Report_2025/chapter6.html
    description: chapter 6, weighting, downloaded
  - kind: url
    value: https://www.gov.uk/government/statistics/national-travel-survey-technical-reports
    description: gov.uk index of NTS technical reports, which links the 2025 edition
artifacts:
  - sha256: c8204565dd3a408fba715e463b1093b31826556e9a2a2fc6b730dc64ea0707f6
    bytes: 157899
    media_type: text/html
    retrieved: 2026-10-20
    from: 0
    vault: none
    redistributable: false
  - sha256: 6570440b9f0ea4c3c8bb7fe3b09de20f754744a59ed0edbc2009071342a22818
    bytes: 93363
    media_type: text/html
    retrieved: 2026-10-20
    from: 1
    vault: none
    redistributable: false
---

Department for Transport, *National Travel Survey 2025: Technical report*, "Last updated: 10
September 2026". The gov.uk index lists it with the earlier editions.

- **§4.10, Allocation of Travel Weeks**: "each quota month was assigned a non-overlapping
  sequence of 30 to 31 travel week start dates", with travel weeks spread so "that an equal
  number of travel weeks would begin on each day in that month's sequence". This makes it
  "possible to capture not only variations in travel behaviour within a month, but also
  differences across days of the week".
- **§6.4.1, The travel diary**: diary start days "were not evenly spread across all 7 days of
  the week", so the start weight "was rescaled to give an even spread of diary start days
  across the week (14.3% of diaries starting per day)". The diary weights then adjust for the
  drop-off in reported trips through the travel week, across 8 journey-purpose categories.
- **§6.2.4 and §6.3.1, Calibration weighting**: "each calendar quarter of the weights was
  calibrated to 25% of the total to account for variations in response rates across
  different quarters".
- **Not in the report**: how the per-month figures in table NTS0504 take account of month
  length. Chapters 4 and 6 were read for it, and the other chapters and appendices were
  searched for "month" and "days in". Besides §4.10, they turned up only §3's allocation
  of sample points "evenly across a quarter (rather than a month)" and the month the address
  was issued, in the household participation model of §6.2.2.

**Redistribution.** The gov.uk index page says "All content is available under the Open
Government Licence v3.0, except where otherwise stated". The report's own pages, hosted on
github.io, carry no licence statement, so `redistributable: false`. No vault is configured,
so `vault: none`.
