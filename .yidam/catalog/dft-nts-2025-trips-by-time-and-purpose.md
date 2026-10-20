---
name: "DfT National Travel Survey: 2025 — NTS0501 trips in progress by time of day, NTS0502 trip start time by purpose"
description: "England's National Travel Survey for 2025 (published September 2026): trips per person and purpose shares from the release, and the NTS0501 and NTS0502 tables of trips by hour and day, parsed directly from the ODS files."
type: dataset
obtained: true
retrieved: 2026-10-18
location:
  - kind: url
    value: https://www.gov.uk/government/statistics/national-travel-survey-2025
    description: release page
  - kind: url
    value: https://assets.publishing.service.gov.uk/media/6a9ecdd52f184e71435555dc/nts0501.ods
    description: NTS0501 ODS, parsed
  - kind: url
    value: https://assets.publishing.service.gov.uk/media/6a9ecdd5474b8101ece46434/nts0502.ods
    description: NTS0502 ODS, parsed; downloaded again and hashed on 2026-10-20
artifacts:
  - sha256: c76a9baa2e90319cd6e559e5d019ee297c040b518f8b7ca7a31a745ca97944fb
    bytes: 164760
    media_type: application/vnd.oasis.opendocument.spreadsheet
    retrieved: 2026-10-20
    from: 2
    vault: none
    redistributable: false
---

Department for Transport, *National Travel Survey: 2025*, England. NTS0501 is "Trips in
progress by time of day and day of week - index" (average hour = 100). NTS0502 is "Trip
start time by trip purpose (Monday to Friday only)".

**Release text** (main findings and factsheet; read through a page summary). There were 841
trips per person in 2025, against 922 in 2024 and 953 in 2019. Shopping was the most common
purpose, at 145 trips per person or 17% of trips; commuting was 112 trips, or 13%. In 2025
most travel diaries moved from paper to digital, which DfT says lowered recorded trips,
especially short walks and shopping, personal business and leisure trips. Changes from 2024
need care.

**The digital diary** (read 2026-10-19). The main findings: "In January 2025, the NTS digital
diary was introduced as the primary tool for travel data collection for the NTS with 74% of
households completing their diaries digitally." "Trips for shopping and leisure purposes
appear to have lower rates of recording, whereas commuting and education trips have no
apparent fall in recording. There appears to be no systematic effect on measures of trip
length or duration". NTS0502's cover sheet: the change "has resulted in a fall in the overall
average number of trips recorded per person, with the most notable impacts in short walks,
trips by car, and trips made for shopping, personal business and leisure purposes." Neither
these, nor the quality report, nor NatCen's decomposition of the fall says anything about
the time of day at which trips start.

**NTS0502, 2025, weekdays** (parsed):
- **All trips.** 13% of weekday trips start 08:00–08:59, the peak hour, and 12% start
  15:00–15:59.
- **Education.** 37% start 08:00–08:59, 35% start 15:00–15:59 and 10% start 07:00–07:59.
- **Escort education.** 40% start 08:00–08:59 and 31% start 15:00–15:59.
- **Commuting.** 16% start in the 07:00 hour, 12% at 08:00, 11% at 16:00 and 14% at 17:00.
- **Shopping.** Trips peak 11:00–11:59, at 13%.
- **Mix by hour.** Trips starting 08:00–08:59 are 29% education, 27% escort education and 15%
  commuting.
- **All-day purpose mix.** Commuting 16%, education 10%, escort education 9%, shopping 15%,
  visiting friends, entertainment and sport 17%.

**NTS0501, 2025, index** (parsed):
- Monday to Friday: 135 at 07:00, 306 at 08:00 (the peak), 159 at 09:00, 273 at 15:00, 208 at
  16:00 and 203 at 17:00.
- Saturday peaks at 248 at 11:00; Sunday at 214 at 11:00.

**Full tables, re-read 2026-10-18.** Both ODS files were fetched again and every 2025 row
was parsed, so the [start-time model](../corpus/model/nts-2025-weekday-start-time-distribution.yml)
holds complete 24-hour distributions and not only the peaks above. The two sheet labels
are easy to confuse, so they are identified here by what their rows sum to. Sheet `NTS0502b_purpose_by_start_time`
holds each purpose's spread over the day: each row sums to 100 across hours. Sheet
`NTS0502a_start_time_by_purpose` holds the purpose mix within each hour: each row sums to 100
across purposes. NTS0501's all-day index, with the average day = 100, is 105.1 for Monday to
Friday, 95.8 for Saturday and 78.8 for Sunday. Its car-driver rows index 161 at 07:00 and 275
at 08:00 on weekdays. Note 1: trips with no reported start time are excluded. Note 2: years
to 2019 are five-year pools; 2020 onward are single years.

**NTS0502b, earlier years, read 2026-10-20.** The file was fetched again; its cover sheet says
"Last updated: 10 September 2026". Sheet `NTS0502b_purpose_by_start_time` holds every year:
rolling five-year pools from 2002 to 2006 through 2015 to 2019, then 2020 to 2025 singly.
Each row carries an unweighted sample size in thousands of trips. For 2022, 2023, 2024 and
2025 these are, for commuting, 14.8, 25.1, 28.4 and 33.9; for education, 8.5, 14.7, 17.4 and
22.0; for escort education, 8.0, 13.4, 16.4 and 19.6; for shopping, 15.3, 28.5, 34.6 and
35.9; and for all purposes, 97.2, 173.9, 210.9 and 234.3. The pool for 2015 to 2019 has 967.2
for all purposes. Shares at the peak hours, read to one decimal:

| Purpose, hour | 2015 to 2019 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|
| Commuting, 07:00 | 15.8 | 15.0 | 15.3 | 15.2 | 15.6 |
| Commuting, 08:00 | 13.2 | 14.3 | 13.2 | 13.4 | 12.2 |
| Commuting, 17:00 | 14.5 | 13.9 | 12.9 | 13.6 | 13.6 |
| Education, 08:00 | 38.1 | 39.3 | 38.6 | 37.1 | 37.3 |
| Education, 15:00 | 32.1 | 31.7 | 32.7 | 33.8 | 34.9 |
| Escort education, 08:00 | 36.7 | 41.8 | 38.2 | 39.2 | 40.2 |
| Escort education, 15:00 | 32.4 | 30.7 | 30.1 | 31.7 | 31.2 |
| Shopping, 11:00 | 13.0 | 12.4 | 12.5 | 12.4 | 13.0 |
| Shopping, 13:00 | 9.4 | 9.1 | 9.3 | 9.4 | 10.0 |
| All purposes, 08:00 | 12.0 | 13.7 | 12.6 | 12.3 | 12.9 |
| All purposes, 15:00 | 11.3 | 12.0 | 11.5 | 11.7 | 12.0 |

**NTS0502a, 2025, the school purposes by hour, read 2026-10-20** from the same file.
Education and escort education together are 55.68% of weekday trips starting 08:00–08:59,
51.37% of those starting 15:00–15:59 and 18.65% of all weekday trips. In NTS0502b, all
purposes' 2025 row gives 12.94% of weekday trips starting at 08:00 and 12.03% at 15:00.

The table gives no confidence intervals. The cover sheet says the results are weighted, that
"Data for 2020 to 2022 were affected by changes in the methodology of data collection,
changes in travel behaviour and a reduction of data collected due to the coronavirus
(COVID-19) pandemic", and that "Sample sizes for 2023 onwards have increased". It states no
licence, and none was read for the file, so `redistributable: false`. No vault is
configured, so `vault: none`.

The sibling corpus traffic-design catalogs NTS0502b and NTS0613 for its school-run demand
profile. This entry is the activity-side read of the same survey and does not repeat the
mode-share tables.
