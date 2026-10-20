---
name: "DfT National Travel Survey: 2025 — NTS0504 trips by day of week and by month, by purpose and mode"
description: "England's National Travel Survey table NTS0504: average trips per person by day of the week (per year) and by month (per month), by purpose and by mode, 2002 onwards. Parsed directly from the ODS file."
type: dataset
obtained: true
retrieved: 2026-10-18
location:
  - kind: url
    value: https://www.gov.uk/government/statistical-data-sets/nts05-trips
    description: NTS05 table index, which lists NTS0501, NTS0502 and NTS0504
  - kind: url
    value: https://assets.publishing.service.gov.uk/media/6a9ecdd5f36e1f225ecb7e91/nts0504.ods
    description: NTS0504 ODS, parsed; downloaded again and hashed on 2026-10-20
artifacts:
  - sha256: 6e45c7e1d7520a6496b7636e545b30c4484da95887dbf34b08149b2a63f17ce4
    bytes: 164736
    media_type: application/vnd.oasis.opendocument.spreadsheet
    retrieved: 2026-10-20
    from: 1
    vault: none
    redistributable: false
---

Department for Transport, *National Travel Survey: 2025*, England, table NTS0504. It is the
same release as the [NTS0501–0502 entry](dft-nts-2025-trips-by-time-and-purpose.md). It has
four sheets: (a) day by mode, (b) day by purpose, (c) month by mode and (d) month by purpose.
Only (b) and (d) were read for figures.

**How it was read.** Every 2025 and 2015–2019 row of sheets (b) and (d) was parsed. The 2025
monthly purpose figures sum to 841.3 trips per person a year, 112.1 commuting and 145.6
shopping. That matches the release's 841, 112 and 145. Years to 2019 are five-year pools,
2020–22 single years, 2023–24 a two-year pool and 2025 a single year (note 2). The 2025
monthly samples are 23,000–29,000 trips each. The 2015–19 pool has about 98,000–118,000.

**Note 8.** A month is the month in which the respondent's travel week ended. The
per-month figure "takes account of the number of days in each month". The note does not
say whether that means scaling to a common month length.

**NTS0504d, 2025, trips per person per month:**
- **All purposes.** Lowest in April, at 65.3. Highest in October, at 74.6.
- **Education.** 0.14 in August, against 3.89 in April, 4.19 in July and 5.2–7.3 in the
  other months. Escort education is 0.13 in August.
- **Shopping.** Highest in December at 14.40, then August 13.73 and October 13.59. Lowest in
  July at 10.58.
- **Holiday or day trip.** Highest in August at 5.69. Lowest in January at 2.25.

**NTS0504d, 2015–2019:** Education 0.26 in August; shopping highest in December at 16.35;
holiday or day trip highest in August at 6.07; all purposes 74.1 in August to 85.0 in May.

**NTS0504d, monthly values read 2026-10-20** to test how note 8's month length is handled.
Every row of sheet (d) was parsed again. Its year labels are rolling five-year pools, 2002 to
2006 through 2015 to 2019, then single years 2020 to 2025. The sheet has separate 2023 and
2024 rows, although note 2 says 2023 to 2024 "are presented as two years combined". Trips per
person per month, January to December:
- **All purposes, 2015 to 2019**: 77.80, 74.81, 84.74, 79.48, 84.96, 81.34, 82.93, 74.05,
  79.68, 81.83, 79.81, 78.62; sum 960.1.
- **All purposes, 2025**: 69.29, 65.95, 72.75, 65.35, 72.25, 69.11, 68.41, 68.94, 72.36,
  74.58, 69.88, 72.46; sum 841.3.
- **Shopping, 2015 to 2019**: 14.76, 13.91, 15.43, 15.78, 16.19, 14.90, 15.50, 15.88, 15.33,
  15.58, 14.81, 16.35; sum 184.4.
- **Shopping, 2025**: 12.43, 10.99, 12.36, 11.58, 11.02, 11.82, 10.58, 13.73, 11.51, 13.59,
  11.56, 14.40; sum 145.6.

**NTS0504d, December against the year, every year group, read 2026-10-20.** The file was
fetched again and hashed. December's shopping trips per person and the year's total, with
the unweighted sample for December in thousands of trips across all purposes:

| Year | Shopping, December | Shopping, year | December sample |
|---|---|---|---|
| 2002 to 2006 | 19.39 | 217.8 | 120.3 |
| 2004 to 2008 | 19.54 | 209.3 | 119.9 |
| 2009 to 2013 | 16.55 | 192.8 | 110.3 |
| 2015 to 2019 | 16.35 | 184.4 | 110.7 |
| 2020 | 12.36 | 134.9 | 9.1 |
| 2021 | 13.32 | 133.6 | 7.5 |
| 2022 | 14.55 | 151.8 | 8.9 |
| 2023 | 14.91 | 168.7 | 22.6 |
| 2024 | 15.09 | 167.3 | 22.2 |
| 2025 | 14.40 | 145.6 | 24.4 |

All fourteen five-year pools, 2002 to 2006 through 2015 to 2019, were read. Their December
shopping lies between 16.14 and 19.54. All purposes in December were 78.62 in 2015 to 2019
and 72.46 in 2025. No confidence interval is given for these rows. No licence is stated in
the file, and none was read for it, so `redistributable: false`. No vault is configured, so
`vault: none`.

**NTS0504b, 2025, trips per person per year by day of week:**
- **Shopping.** 30.1 on Saturday, 22.0 on Friday, 17.6–20.0 Monday to Thursday and 19.0 on
  Sunday.
- **All purposes.** 122.7–129.1 Monday to Friday, 114.8 on Saturday and 94.1 on Sunday.
