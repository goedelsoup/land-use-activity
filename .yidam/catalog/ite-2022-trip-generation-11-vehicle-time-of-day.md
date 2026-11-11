---
name: "ITE (2022) — Trip Generation Manual 11th edition, vehicle time-of-day distribution appendix"
description: "ITE's published Excel appendix, revised May 2022, giving for each of 86 land uses the hourly distribution of entering and exiting vehicle trips at the site's driveways, as a percent of 24-hour vehicle trips, in clock hours and in hour-long windows at 15-minute steps. Read here for LU 110, 140, 150, 210, 215, 220, 221, 520, 525, 710, 820 and 945, General Urban/Suburban."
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

Read again 2026-10-20 for four more land uses, all General Urban/Suburban. Values are total /
entering / exiting, percent of 24-hour vehicle trips. Hours not listed are given in the
sheet. A cell holding the integer 0 rather than a computed fraction is read as 0.0.
- **LU 710 General Office Building**, weekday, 11 data sites:

  | Hour | Total | Entering | Exiting |
  |---|---|---|---|
  | 12:00 - 1:00 AM | 0.1 | 0.2 | 0.1 |
  | 6:00 - 7:00 AM | 2.6 | 4.8 | 0.5 |
  | 7:00 - 8:00 AM | 7.8 | 13.6 | 2.0 |
  | 8:00 - 9:00 AM | 8.9 | 14.3 | 3.4 |
  | 10:00 - 11:00 AM | 5.7 | 5.5 | 6.0 |
  | 11:00 - 12:00 PM | 8.1 | 6.0 | 10.3 |
  | 12:00 - 1:00 PM | 10.2 | 10.2 | 10.1 |
  | 2:00 - 3:00 PM | 7.4 | 8.3 | 6.5 |
  | 3:00 - 4:00 PM | 7.8 | 7.3 | 8.4 |
  | 4:00 - 5:00 PM | 10.3 | 5.4 | 15.2 |
  | 5:00 - 6:00 PM | 9.9 | 4.0 | 15.8 |
  | 7:00 - 8:00 PM | 1.6 | 0.9 | 2.3 |
  | 9:00 - 10:00 PM | 1.1 | 0.5 | 1.6 |

  The largest window total is 4:30 - 5:30 PM (11.6; 5.0 entering, 18.1 exiting); the
  largest morning window is 7:30 - 8:30 AM (10.9; 18.6 entering, 3.2 exiting).
- **LU 820 Shopping Center (>150k)**, starred as revised. Weekday, 24 data sites:

  | Hour | Total | Entering | Exiting |
  |---|---|---|---|
  | 12:00 - 1:00 AM | 0.1 | 0.1 | 0.1 |
  | 6:00 - 7:00 AM | 0.6 | 0.8 | 0.5 |
  | 7:00 - 8:00 AM | 1.5 | 1.9 | 1.2 |
  | 8:00 - 9:00 AM | 2.3 | 2.8 | 1.8 |
  | 10:00 - 11:00 AM | 5.9 | 6.8 | 5.0 |
  | 12:00 - 1:00 PM | 8.9 | 9.3 | 8.5 |
  | 2:00 - 3:00 PM | 7.9 | 7.5 | 8.2 |
  | 3:00 - 4:00 PM | 7.9 | 7.8 | 8.1 |
  | 4:00 - 5:00 PM | 8.3 | 8.3 | 8.3 |
  | 5:00 - 6:00 PM | 8.5 | 8.4 | 8.5 |
  | 7:00 - 8:00 PM | 6.5 | 6.3 | 6.6 |
  | 9:00 - 10:00 PM | 3.1 | 1.8 | 4.4 |

  Saturday, 1 data site: 8.8 total at 12:00 - 1:00 PM, 9.8 at 1:00 - 2:00, 9.9 at 2:00 -
  3:00, 9.7 at 3:00 - 4:00 and 9.6 at 4:00 - 5:00 PM. The revised sheet gives clock hours
  only.
- **LU 520 Elementary School**, weekday, 13 data sites:

  | Hour | Total | Entering | Exiting |
  |---|---|---|---|
  | 12:00 - 1:00 AM | 0.0 | 0.0 | 0.0 |
  | 6:00 - 7:00 AM | 2.3 | 3.2 | 1.4 |
  | 7:00 - 8:00 AM | 31.0 | 35.7 | 26.3 |
  | 8:00 - 9:00 AM | 13.0 | 11.6 | 14.4 |
  | 10:00 - 11:00 AM | 2.0 | 1.9 | 2.1 |
  | 12:00 - 1:00 PM | 2.4 | 2.7 | 2.2 |
  | 2:00 - 3:00 PM | 15.4 | 14.7 | 16.0 |
  | 3:00 - 4:00 PM | 10.3 | 8.5 | 12.1 |
  | 4:00 - 5:00 PM | 8.2 | 7.0 | 9.4 |
  | 5:00 - 6:00 PM | 5.2 | 4.9 | 5.6 |
  | 7:00 - 8:00 PM | 0.2 | 0.2 | 0.2 |
  | 9:00 - 10:00 PM | 0.0 | 0.0 | 0.0 |

  The largest window total is 7:15 - 8:15 AM (35.5; 38.3 entering, 32.7 exiting).
- **LU 210 Single-Family Detached Housing**: weekday 7 data sites, Saturday 3, Sunday 2.
  Weekday:

  | Hour | Total | Entering | Exiting |
  |---|---|---|---|
  | 12:00 - 1:00 AM | 0.3 | 0.5 | 0.2 |
  | 6:00 - 7:00 AM | 3.7 | 1.6 | 5.8 |
  | 7:00 - 8:00 AM | 6.5 | 3.1 | 10.0 |
  | 8:00 - 9:00 AM | 6.2 | 3.8 | 8.5 |
  | 10:00 - 11:00 AM | 4.9 | 4.2 | 5.6 |
  | 12:00 - 1:00 PM | 5.7 | 5.7 | 5.7 |
  | 2:00 - 3:00 PM | 6.6 | 7.1 | 6.1 |
  | 3:00 - 4:00 PM | 7.5 | 8.7 | 6.2 |
  | 4:00 - 5:00 PM | 8.9 | 10.5 | 7.4 |
  | 5:00 - 6:00 PM | 8.7 | 10.0 | 7.3 |
  | 7:00 - 8:00 PM | 5.1 | 6.1 | 4.2 |
  | 9:00 - 10:00 PM | 3.3 | 4.4 | 2.3 |

  Saturday's largest hours are 3:00 - 4:00 PM (9.2), 5:00 - 6:00 PM (8.4) and 10:00 -
  11:00 AM (8.2); Sunday's are
  10:00 - 11:00 AM (11.5), and 1:00 - 2:00 PM and 5:00 - 6:00 PM (9.8 each).

Read again 2026-10-20 for two more land uses. Values are total / entering / exiting, percent
of 24-hour vehicle trips, read the same way.
- **LU 221 Multifamily Housing (Mid-Rise)**. Five columns, each with a subcategory and a
  setting. "Not Close to Rail transit", General Urban/Suburban: weekday 6 data sites,
  Saturday 1, Sunday 1. "Not Close to Rail transit", Dense Multi-Use Urban, weekday 1. "Close
  to Rail transit", Dense Multi-Use Urban, weekday 1. Weekday, Not Close to Rail transit,
  General Urban/Suburban:

  | Hour | Total | Entering | Exiting |
  |---|---|---|---|
  | 12:00 - 1:00 AM | 0.8 | 1.2 | 0.4 |
  | 6:00 - 7:00 AM | 4.4 | 1.0 | 7.8 |
  | 7:00 - 8:00 AM | 8.6 | 2.5 | 14.7 |
  | 8:00 - 9:00 AM | 7.8 | 3.0 | 12.5 |
  | 10:00 - 11:00 AM | 3.7 | 2.7 | 4.6 |
  | 12:00 - 1:00 PM | 4.6 | 4.3 | 4.8 |
  | 2:00 - 3:00 PM | 3.9 | 4.1 | 3.7 |
  | 3:00 - 4:00 PM | 4.9 | 5.9 | 3.8 |
  | 4:00 - 5:00 PM | 7.2 | 9.2 | 5.1 |
  | 5:00 - 6:00 PM | 9.4 | 13.1 | 5.8 |
  | 6:00 - 7:00 PM | 9.0 | 12.1 | 6.0 |
  | 7:00 - 8:00 PM | 7.4 | 9.4 | 5.4 |
  | 9:00 - 10:00 PM | 4.0 | 6.5 | 1.5 |

  Entering exceeds exiting in every hour from 2:00 PM to 3:00 AM. The largest window total is
  5:15 - 6:15 PM (9.4; 13.2 entering, 5.6 exiting); the largest morning window is 7:15 - 8:15
  AM (9.2; 2.9, 15.6). Of the one-site Dense Multi-Use Urban columns, the one not close to rail
  transit has its largest weekday hour at 7:00 - 8:00 AM (9.8), with 6:00 - 7:00 PM at 9.4;
  the one close to it has 5:00 - 6:00 PM (7.7), with 8:00 - 9:00 AM at 7.5. The one-site
  Saturday column's largest hour is 5:00 - 6:00 PM (7.7), and Sunday's are 3:00 - 4:00 PM
  and 6:00 - 7:00 PM (7.8 each).
- **LU 525 High School**, General Urban/Suburban, weekday, 2 data sites:

  | Hour | Total | Entering | Exiting |
  |---|---|---|---|
  | 12:00 - 1:00 AM | 0.1 | 0.1 | 0.0 |
  | 5:00 - 6:00 AM | 0.5 | 0.6 | 0.4 |
  | 6:00 - 7:00 AM | 7.5 | 10.4 | 4.6 |
  | 7:00 - 8:00 AM | 22.4 | 31.3 | 13.3 |
  | 8:00 - 9:00 AM | 6.5 | 8.9 | 4.0 |
  | 10:00 - 11:00 AM | 3.5 | 3.5 | 3.5 |
  | 12:00 - 1:00 PM | 4.0 | 3.4 | 4.7 |
  | 2:00 - 3:00 PM | 4.9 | 5.9 | 3.9 |
  | 3:00 - 4:00 PM | 18.4 | 9.0 | 27.9 |
  | 4:00 - 5:00 PM | 7.5 | 6.3 | 8.7 |
  | 5:00 - 6:00 PM | 10.4 | 8.2 | 12.7 |
  | 6:00 - 7:00 PM | 3.5 | 2.3 | 4.8 |
  | 7:00 - 8:00 PM | 0.9 | 0.3 | 1.6 |

  Every hour from 8:00 PM to 5:00 AM is 0.1 or less. The largest window total is 7:00 - 8:00
  AM (22.4); in the afternoon, 2:45 - 3:45 PM (18.4; 10.9 entering, 26.1 exiting) matches, to one decimal, the
  3:00 - 4:00 PM clock hour.

Read again 2026-10-21 for every clock hour of the four housing uses, all weekday, General
Urban/Suburban. Values are total / entering / exiting, percent of 24-hour vehicle trips, each
cell's computed fraction rounded to one decimal as the sheet displays it. Rounded so, the
24 totals sum to 100.2 for 210 and 220, 99.9 for 215 and 100.0 for 221.
- **LU 210, the hours not listed above:** 1:00 - 2:00 AM 0.2 / 0.2 / 0.1; 2:00 - 3:00 AM 0.2 / 0.3 / 0.1; 3:00 - 4:00 AM 0.2 / 0.2 / 0.2; 4:00 - 5:00 AM 0.6 / 0.3 / 0.8; 5:00 - 6:00 AM 1.2 / 0.5 / 2.0; 9:00 - 10:00 AM 4.6 / 3.3 / 5.8; 11:00 - 12:00 PM 5.3 / 5.4 / 5.1; 1:00 - 2:00 PM 6.1 / 6.1 / 6.0; 6:00 - 7:00 PM 7.2 / 8.5 / 5.9; 8:00 - 9:00 PM 4.6 / 6.1 / 3.1; 10:00 - 11:00 PM 1.6 / 2.1 / 1.0; 11:00 - 12:00 AM 1.0 / 1.3 / 0.6.
- **LU 221, Not Close to Rail transit, the hours not listed above:** 1:00 - 2:00 AM 0.4 / 0.6 / 0.3; 2:00 - 3:00 AM 0.2 / 0.3 / 0.1; 3:00 - 4:00 AM 0.2 / 0.2 / 0.2; 4:00 - 5:00 AM 0.3 / 0.1 / 0.5; 5:00 - 6:00 AM 1.2 / 0.4 / 2.0; 9:00 - 10:00 AM 4.5 / 2.2 / 6.9; 11:00 - 12:00 PM 3.7 / 3.4 / 4.0; 1:00 - 2:00 PM 4.4 / 4.4 / 4.4; 8:00 - 9:00 PM 5.4 / 7.7 / 3.1; 10:00 - 11:00 PM 2.6 / 3.7 / 1.6; 11:00 - 12:00 AM 1.4 / 2.1 / 0.8.
- **LU 215 Single-Family Attached Housing**, weekday, 7 data sites. One column, no
  subcategory:

  | Hour | Total | Entering | Exiting |
  |---|---|---|---|
  | 12:00 - 1:00 AM | 0.5 | 0.7 | 0.3 |
  | 1:00 - 2:00 AM | 0.2 | 0.4 | 0.1 |
  | 2:00 - 3:00 AM | 0.3 | 0.2 | 0.3 |
  | 3:00 - 4:00 AM | 0.3 | 0.3 | 0.4 |
  | 4:00 - 5:00 AM | 0.7 | 0.4 | 1.0 |
  | 5:00 - 6:00 AM | 1.4 | 0.1 | 2.6 |
  | 6:00 - 7:00 AM | 3.5 | 1.1 | 5.8 |
  | 7:00 - 8:00 AM | 7.9 | 2.7 | 13.2 |
  | 8:00 - 9:00 AM | 6.6 | 3.8 | 9.3 |
  | 9:00 - 10:00 AM | 5.3 | 3.7 | 6.9 |
  | 10:00 - 11:00 AM | 4.1 | 4.0 | 4.3 |
  | 11:00 - 12:00 PM | 5.3 | 4.8 | 5.7 |
  | 12:00 - 1:00 PM | 5.2 | 5.4 | 5.1 |
  | 1:00 - 2:00 PM | 4.7 | 4.5 | 4.8 |
  | 2:00 - 3:00 PM | 5.8 | 5.5 | 6.0 |
  | 3:00 - 4:00 PM | 6.5 | 8.2 | 4.8 |
  | 4:00 - 5:00 PM | 7.5 | 9.8 | 5.1 |
  | 5:00 - 6:00 PM | 9.4 | 12.1 | 6.8 |
  | 6:00 - 7:00 PM | 8.2 | 9.8 | 6.6 |
  | 7:00 - 8:00 PM | 5.9 | 7.3 | 4.5 |
  | 8:00 - 9:00 PM | 4.7 | 5.9 | 3.5 |
  | 9:00 - 10:00 PM | 3.0 | 4.8 | 1.3 |
  | 10:00 - 11:00 PM | 2.0 | 3.0 | 1.1 |
  | 11:00 - 12:00 AM | 0.9 | 1.5 | 0.4 |

  The largest window total is 5:15 - 6:15 PM (9.6; 11.8 entering, 7.4 exiting); the largest
  morning window is 7:15 - 8:15 AM (8.2; 3.0, 13.4).
- **LU 220 Multifamily Housing (Low-Rise)**. Two columns, both General Urban/Suburban,
  weekday: "Not Close to Rail Transit", 6 data sites, and "Close to Rail Transit", 1 data
  site. Not Close to Rail Transit:

  | Hour | Total | Entering | Exiting |
  |---|---|---|---|
  | 12:00 - 1:00 AM | 0.7 | 0.9 | 0.4 |
  | 1:00 - 2:00 AM | 0.4 | 0.5 | 0.3 |
  | 2:00 - 3:00 AM | 0.4 | 0.4 | 0.4 |
  | 3:00 - 4:00 AM | 0.4 | 0.4 | 0.3 |
  | 4:00 - 5:00 AM | 0.9 | 0.3 | 1.4 |
  | 5:00 - 6:00 AM | 1.6 | 0.5 | 2.6 |
  | 6:00 - 7:00 AM | 4.2 | 1.4 | 6.9 |
  | 7:00 - 8:00 AM | 6.5 | 2.0 | 10.8 |
  | 8:00 - 9:00 AM | 5.8 | 3.1 | 8.5 |
  | 9:00 - 10:00 AM | 3.9 | 2.9 | 4.9 |
  | 10:00 - 11:00 AM | 3.6 | 2.4 | 4.8 |
  | 11:00 - 12:00 PM | 4.3 | 3.8 | 4.7 |
  | 12:00 - 1:00 PM | 4.3 | 4.5 | 4.1 |
  | 1:00 - 2:00 PM | 4.2 | 4.0 | 4.4 |
  | 2:00 - 3:00 PM | 5.2 | 5.6 | 4.9 |
  | 3:00 - 4:00 PM | 6.1 | 6.9 | 5.3 |
  | 4:00 - 5:00 PM | 7.9 | 10.1 | 5.6 |
  | 5:00 - 6:00 PM | 9.5 | 11.4 | 7.6 |
  | 6:00 - 7:00 PM | 8.2 | 9.7 | 6.7 |
  | 7:00 - 8:00 PM | 6.4 | 8.1 | 4.7 |
  | 8:00 - 9:00 PM | 5.9 | 7.7 | 4.2 |
  | 9:00 - 10:00 PM | 4.4 | 6.0 | 2.7 |
  | 10:00 - 11:00 PM | 3.5 | 4.7 | 2.4 |
  | 11:00 - 12:00 AM | 1.9 | 2.5 | 1.4 |

  The largest window total is 4:45 - 5:45 PM (9.7; 12.0 entering, 7.4 exiting); the largest
  morning window is 7:30 - 8:30 AM (6.7; 2.9, 10.4). The one-site Close to Rail Transit
  column is not read here.

Read again 2026-11-10 for every clock hour of 110, 140, 710 and 820, all weekday, General
Urban/Suburban, read the same way. Rounded so, the 24 totals sum to 99.7 for 110, 99.8 for
140 and 710, and 100.1 for 820. Every hour listed above for these four matches.
- **LU 110, the hours not listed above:** 12:00 - 1:00 AM 0.0 / 0.0 / 0.0; 1:00 - 2:00 AM 0.0 / 0.0 / 0.1; 2:00 - 3:00 AM 0.0 / 0.0 / 0.1; 3:00 - 4:00 AM 0.0 / 0.1 / 0.0; 9:00 - 10:00 AM 7.3 / 7.3 / 7.3; 10:00 - 11:00 AM 7.7 / 7.7 / 7.8; 11:00 - 12:00 PM 7.5 / 6.5 / 8.5; 1:00 - 2:00 PM 7.9 / 8.5 / 7.3; 2:00 - 3:00 PM 8.1 / 7.3 / 8.9; 7:00 - 8:00 PM 0.0 / 0.0 / 0.1; 8:00 PM to 12:00 AM 0.0 / 0.0 / 0.0 each hour.
- **LU 140, the hours not listed above:** 1:00 - 2:00 AM 0.9 / 0.3 / 1.4; 2:00 - 3:00 AM 0.7 / 0.3 / 1.0; 3:00 - 4:00 AM 0.5 / 0.4 / 0.7; 9:00 - 10:00 AM 3.4 / 3.9 / 3.0; 11:00 - 12:00 PM 5.6 / 6.3 / 4.9; 1:00 - 2:00 PM 6.7 / 6.7 / 6.7; 7:00 - 8:00 PM 1.3 / 1.1 / 1.5; 8:00 - 9:00 PM 1.2 / 1.0 / 1.5; 9:00 - 10:00 PM 1.6 / 1.2 / 2.1; 10:00 - 11:00 PM 2.0 / 1.7 / 2.4.
- **LU 710, the hours not listed above:** 1:00 - 2:00 AM 0.0 / 0.0 / 0.1; 2:00 - 3:00 AM 0.0 / 0.0 / 0.0; 3:00 - 4:00 AM 0.1 / 0.0 / 0.1; 4:00 - 5:00 AM 0.2 / 0.2 / 0.2; 5:00 - 6:00 AM 0.3 / 0.4 / 0.1; 9:00 - 10:00 AM 5.3 / 6.3 / 4.4; 1:00 - 2:00 PM 7.8 / 9.0 / 6.6; 6:00 - 7:00 PM 2.1 / 1.7 / 2.6; 8:00 - 9:00 PM 1.0 / 0.7 / 1.3; 10:00 - 11:00 PM 1.2 / 0.3 / 2.1; 11:00 - 12:00 AM 0.3 / 0.4 / 0.2.
- **LU 820, weekday, the hours not listed above:** 1:00 - 2:00 AM 0.1 / 0.1 / 0.1; 2:00 - 3:00 AM 0.1 / 0.1 / 0.1; 3:00 - 4:00 AM 0.1 / 0.1 / 0.1; 4:00 - 5:00 AM 0.1 / 0.1 / 0.1; 5:00 - 6:00 AM 0.4 / 0.4 / 0.5; 9:00 - 10:00 AM 3.9 / 4.8 / 3.0; 11:00 - 12:00 PM 7.5 / 8.2 / 7.0; 1:00 - 2:00 PM 8.5 / 8.4 / 8.6; 6:00 - 7:00 PM 7.4 / 7.4 / 7.5; 8:00 - 9:00 PM 5.1 / 4.1 / 6.1; 10:00 - 11:00 PM 3.6 / 3.2 / 4.0; 11:00 - 12:00 AM 1.8 / 1.6 / 2.1.

Read again 2026-11-10 for LU 945, weekday, General Urban/Suburban, read the same way.
- **LU 945 Convenience Store/Gas Station**. Two columns, both General Urban/Suburban,
  weekday: subcategory "GFA (2-4k)", 38 data sites, and "GFA (4-10k)", 5 data sites. GFA
  (2-4k):

  | Hour | Total | Entering | Exiting |
  |---|---|---|---|
  | 12:00 - 1:00 AM | 0.9 | 0.9 | 0.9 |
  | 1:00 - 2:00 AM | 0.5 | 0.5 | 0.5 |
  | 2:00 - 3:00 AM | 0.5 | 0.4 | 0.5 |
  | 3:00 - 4:00 AM | 0.5 | 0.5 | 0.6 |
  | 4:00 - 5:00 AM | 1.0 | 1.0 | 1.1 |
  | 5:00 - 6:00 AM | 2.3 | 2.3 | 2.2 |
  | 6:00 - 7:00 AM | 4.6 | 4.7 | 4.5 |
  | 7:00 - 8:00 AM | 6.2 | 6.2 | 6.1 |
  | 8:00 - 9:00 AM | 5.9 | 5.8 | 5.9 |
  | 9:00 - 10:00 AM | 5.0 | 5.0 | 5.1 |
  | 10:00 - 11:00 AM | 5.2 | 5.2 | 5.2 |
  | 11:00 - 12:00 PM | 5.3 | 5.3 | 5.2 |
  | 12:00 - 1:00 PM | 5.8 | 5.8 | 5.8 |
  | 1:00 - 2:00 PM | 5.4 | 5.4 | 5.3 |
  | 2:00 - 3:00 PM | 5.9 | 6.1 | 5.8 |
  | 3:00 - 4:00 PM | 6.5 | 6.5 | 6.4 |
  | 4:00 - 5:00 PM | 7.1 | 7.2 | 7.1 |
  | 5:00 - 6:00 PM | 6.9 | 7.0 | 6.9 |
  | 6:00 - 7:00 PM | 6.5 | 6.5 | 6.6 |
  | 7:00 - 8:00 PM | 5.3 | 5.3 | 5.3 |
  | 8:00 - 9:00 PM | 4.4 | 4.3 | 4.5 |
  | 9:00 - 10:00 PM | 3.7 | 3.7 | 3.7 |
  | 10:00 - 11:00 PM | 2.8 | 2.7 | 2.8 |
  | 11:00 - 12:00 AM | 1.9 | 1.8 | 1.9 |

  Rounded so, the 24 totals sum to 100.1. Entering and exiting differ by 0.2 or less in
  every hour. The largest window total between 7 and 9 a.m. is 7:30 - 8:30 AM (6.3; 6.3
  entering, 6.3 exiting), and between 4 and 6 p.m. it is 4:00 - 5:00 PM (7.1; 7.2, 7.1),
  which is also the day's largest clock hour. The GFA (4-10k) column sums to 100.2; its
  largest clock hours are 3:00 - 4:00 PM and 5:00 - 6:00 PM (6.8 each), and its largest
  windows in the two periods are 7:30 - 8:30 AM (6.6) and 4:45 - 5:45 PM (6.8).

Read again 2026-11-11 for LU 150, weekday, General Urban/Suburban, from a copy fetched again
whose hash matches the artifact, read the same way.
- **LU 150 Warehousing**, weekday, 15 data sites, one column, not starred as revised:

  | Hour | Total | Entering | Exiting |
  |---|---|---|---|
  | 12:00 - 1:00 AM | 0.3 | 0.2 | 0.4 |
  | 1:00 - 2:00 AM | 0.5 | 0.2 | 0.8 |
  | 2:00 - 3:00 AM | 0.3 | 0.2 | 0.4 |
  | 3:00 - 4:00 AM | 0.5 | 0.5 | 0.5 |
  | 4:00 - 5:00 AM | 1.2 | 1.2 | 1.2 |
  | 5:00 - 6:00 AM | 3.0 | 3.9 | 2.2 |
  | 6:00 - 7:00 AM | 5.9 | 9.0 | 2.8 |
  | 7:00 - 8:00 AM | 6.5 | 8.6 | 4.6 |
  | 8:00 - 9:00 AM | 6.2 | 7.6 | 4.9 |
  | 9:00 - 10:00 AM | 7.2 | 8.8 | 5.7 |
  | 10:00 - 11:00 AM | 6.0 | 6.0 | 6.0 |
  | 11:00 - 12:00 PM | 7.3 | 7.2 | 7.4 |
  | 12:00 - 1:00 PM | 8.7 | 9.6 | 7.8 |
  | 1:00 - 2:00 PM | 6.2 | 6.7 | 5.6 |
  | 2:00 - 3:00 PM | 7.1 | 7.9 | 6.2 |
  | 3:00 - 4:00 PM | 9.0 | 6.4 | 11.4 |
  | 4:00 - 5:00 PM | 7.4 | 5.0 | 9.7 |
  | 5:00 - 6:00 PM | 6.8 | 4.7 | 8.8 |
  | 6:00 - 7:00 PM | 3.8 | 1.9 | 5.6 |
  | 7:00 - 8:00 PM | 1.3 | 1.0 | 1.5 |
  | 8:00 - 9:00 PM | 0.8 | 0.8 | 0.9 |
  | 9:00 - 10:00 PM | 2.3 | 0.7 | 3.8 |
  | 10:00 - 11:00 PM | 0.9 | 1.3 | 0.5 |
  | 11:00 - 12:00 AM | 0.9 | 0.6 | 1.2 |

  Rounded so, the 24 totals sum to 100.1. The day's largest clock hour and window is 3:00 -
  4:00 PM (9.0). The largest window total between 7 and 9 a.m. is 7:30 - 8:30 AM (7.1; 9.8
  entering, 4.5 exiting), and between 4 and 6 p.m. it is 4:15 - 5:15 PM (8.4; 5.3, 11.4).
  The truck workbook on the same page, "Truck Time of Day Distribution for ITETripGen
  Appendices - Rev date 5-2022", fetched 2026-11-11 (sha256 038ed2ab…), lists 41 land uses
  with truck time-of-day data. 110, 140 and 150 are among them; Industrial Park (130) is
  not. It is not otherwise read here.

**Redistribution.** ITE material, © ITE; the page gives no licence for reuse, so
`redistributable: false`. No vault is configured, so `vault: none`.
