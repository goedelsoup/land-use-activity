---
name: "ITE (2022) — Trip Generation Manual 11th edition, vehicle time-of-day distribution appendix"
description: "ITE's published Excel appendix, revised May 2022, giving for each of 86 land uses the hourly distribution of entering and exiting vehicle trips at the site's driveways, as a percent of 24-hour vehicle trips, in clock hours and in hour-long windows at 15-minute steps. Read here for LU 110 General Light Industrial and LU 140 Manufacturing, weekday, General Urban/Suburban."
type: dataset
obtained: true
retrieved: 2026-10-20
location:
  - kind: url
    value: https://www.ite.org/ITEORG/assets/File/Trip%20Generation%20Appendices%20PUBLISHED/Appendices/Vehicle%20Time%20of%20Day%20Distribution%20%20for%20ITETripGen%20Appendices%20-%20Rev%20date%205-2022.xlsx
    description: the workbook on ite.org, linked as "Time-of-Day Distribution - Vehicle" from https://www.ite.org/tripgenappendices/; downloaded and hashed on 2026-10-20
artifacts:
  - sha256: cbca0d1b104cc90562ac86cc509315b13430fa72cfbdd1d5e57f9a3efc473b48
    bytes: 816413
    media_type: application/vnd.openxmlformats-officedocument.spreadsheetml.sheet
    retrieved: 2026-10-20
    from: 0
    vault: none
    redistributable: false
---

Institute of Transportation Engineers, *Trip Generation Manual*, 11th edition, appendix
"Vehicle Time of Day Distribution for ITETripGen Appendices", revision date May 2022. ITE's
page "Trip Generation Appendices, Trip Generation Manual, 11th Edition" links it as
"Time-of-Day Distribution - Vehicle", next to a truck version and the pass-by tables. The
workbook properties give the creator as "Dell", created 25 July 2018 and last modified 17
May 2023.

Read 2026-10-20.
- **Structure.** The first sheet, "List of Land Uses with Vehicle Time-of-Day Data", lists
  the land uses by series and says "Source: ITE Trip Generation Manual, 11th Edition" and
  "Revised in May 2022*". Six are starred as revised: 223, 251, 260, 310, 820 and 862.
  Then come 86 sheets, one per land use. Each sheet is headed "Hourly Distribution of
  Entering and Exiting Vehicle Trips by Land Use" and gives the land use code, land use,
  setting, time period and "# Data Sites". Under "% of 24-Hour Vehicle Trips" it gives
  Total, Entering and Exiting for the 24 clock hours, then for hour-long windows starting
  every 15 minutes. Cells are formatted to one decimal of percent. Some sheets carry more
  columns, or a subcategory such as a GFA range or proximity to rail transit, in place of
  the site count. Industrial Park (130) has no sheet.
- **Not given:** which sites were counted, when, or whether the Total column weights sites
  by their trips. The entering and exiting columns each sum to 100% over the day.
- **LU 110 General Light Industrial**, General Urban/Suburban, weekday, 27 data sites;
  percent of 24-hour vehicle trips, total / entering / exiting:

  | Hour | Total | Entering | Exiting |
  |---|---|---|---|
  | 4:00 - 5:00 AM | 0.3 | 0.6 | 0.0 |
  | 5:00 - 6:00 AM | 2.9 | 5.4 | 0.4 |
  | 6:00 - 7:00 AM | 3.9 | 7.2 | 0.7 |
  | 7:00 - 8:00 AM | 10.1 | 18.0 | 2.3 |
  | 8:00 - 9:00 AM | 7.7 | 10.8 | 4.6 |
  | 12:00 - 1:00 PM | 9.9 | 9.0 | 10.8 |
  | 3:00 - 4:00 PM | 8.7 | 6.0 | 11.3 |
  | 4:00 - 5:00 PM | 7.5 | 4.1 | 10.8 |
  | 5:00 - 6:00 PM | 9.0 | 1.2 | 16.7 |
  | 6:00 - 7:00 PM | 1.2 | 0.1 | 2.4 |

  Every hour from 7:00 PM to 4:00 AM shows 0.0 total. The largest window totals are 4:30 -
  5:30 PM (11.3; 3.1 entering, 19.5 exiting) and 7:30 - 8:30 AM (11.1; 18.8, 3.4).
- **LU 140 Manufacturing**, General Urban/Suburban, weekday, 20 data sites:

  | Hour | Total | Entering | Exiting |
  |---|---|---|---|
  | 12:00 - 1:00 AM | 1.2 | 0.4 | 2.0 |
  | 4:00 - 5:00 AM | 0.8 | 1.3 | 0.3 |
  | 5:00 - 6:00 AM | 1.6 | 3.0 | 0.1 |
  | 6:00 - 7:00 AM | 9.9 | 17.1 | 2.6 |
  | 7:00 - 8:00 AM | 8.5 | 13.7 | 3.2 |
  | 8:00 - 9:00 AM | 4.4 | 6.2 | 2.7 |
  | 10:00 - 11:00 AM | 3.2 | 3.3 | 3.0 |
  | 12:00 - 1:00 PM | 7.6 | 8.9 | 6.3 |
  | 2:00 - 3:00 PM | 6.1 | 5.1 | 7.1 |
  | 3:00 - 4:00 PM | 14.9 | 9.4 | 20.6 |
  | 4:00 - 5:00 PM | 7.4 | 3.4 | 11.5 |
  | 5:00 - 6:00 PM | 6.1 | 2.6 | 9.6 |
  | 6:00 - 7:00 PM | 1.9 | 1.2 | 2.7 |
  | 11:00 - 12:00 AM | 2.3 | 1.3 | 3.1 |

  The hours from 7:00 PM to 4:00 AM run from 0.5 to 2.3 total. The largest window totals
  are 3:00 - 4:00 PM (14.9; 9.4 entering, 20.6 exiting) and, in the morning, 6:30 - 7:30 AM
  (10.9; 18.0 entering, 3.6 exiting).

**Redistribution.** ITE material, © ITE; the page gives no licence for reuse, so
`redistributable: false`. No vault is configured, so `vault: none`.
