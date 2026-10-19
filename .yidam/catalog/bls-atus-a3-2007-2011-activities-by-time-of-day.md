---
name: "BLS American Time Use Survey, Table A-3 — percent of the population engaging in selected activities by time of day, 2007–11"
description: "Snapshot shares of US persons 15+ engaged in each major ATUS activity category at each hour of the day, pooled 2007–2011. The only hourly ATUS table BLS publishes; read through a page-to-text fetch."
type: dataset
obtained: true
retrieved: 2026-10-18
location:
  - kind: url
    value: https://www.bls.gov/tus/tables/a3_0711.htm
    description: BLS table page, as read
  - kind: url
    value: https://www.bls.gov/tus/tables/a3_0711.pdf
    description: the same table as PDF, text extracted 2026-10-19
---

U.S. Bureau of Labor Statistics, American Time Use Survey, "Table A-3. Percent of the
population engaging in selected activities by time of day, 2007-11". Notes: "Data refer to
persons 15 years and over." "These data are a snapshot of the activities persons were doing
at the time indicated." Footnote 1: "Activities refers to an individual's main activity.
Other activities done simultaneously are not included. All major activity categories (the
activity names that are not indented) include related travel time."

**Day type.** Neither the page nor the PDF says which days the table covers. It uses none of
"weekday", "weekend", "holiday" or "day of the week", and it has no weekday or weekend
columns or panels. Where BLS splits by day type it says so in the title: the tables index
lists Table A-2 as "averages per day on weekdays and weekends". The survey's own definition of
an average day covers "all days of the week", and its sample assigns 10% of respondents to
each weekday and 25% to each weekend day ([ATUS technical note](bls-atus-2025-results.md)).
So the table is read here as an average over all days of the week. That reading is an
inference: the table does not state it.

BLS refuses automated downloads, so the page was read through a page-to-text fetch. Values
were requested verbatim and agreed with a second, independent read.

| Time | Working and work-related | Purchasing goods and services | Educational | Leisure and sports | Eating and drinking | Sleeping |
|---|---|---|---|---|---|---|
| 8 AM | 25.6 | 2.0 | 3.3 | 10.7 | 7.4 | 24.5 |
| 10 AM | 30.9 | 5.8 | 4.5 | 17.3 | 5.3 | 7.6 |
| 12 PM | 24.3 | 7.8 | 3.8 | 19.3 | 17.1 | 3.6 |
| 3 PM | 29.6 | 7.2 | 3.1 | 27.8 | 4.3 | 3.9 |
| 5 PM | 19.6 | 6.6 | 1.9 | 32.2 | 9.0 | 3.0 |
| 8 PM | 7.0 | 3.0 | 1.7 | 51.8 | 9.1 | 5.0 |

Other hours were read only by the first fetch and are not quoted here. That fetch gave
sleeping at 94.9% at 3 AM and leisure at 39.8% at 10 PM.

The statement once here, that no hourly table had been published since 2011, was wrong. The
BLS tables index lists Table A-3 for each year 2021–2025 and for five-year pools 2003–07
through 2015–19. The [2025 table](bls-atus-a3-2025-activities-by-time-of-day.md) is
catalogued.
