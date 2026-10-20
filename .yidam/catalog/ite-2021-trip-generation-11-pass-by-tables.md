---
name: "ITE (2021) — Trip Generation Manual 11th edition, pass-by data and rate tables"
description: "ITE's published Excel appendix giving, for 24 retail, service and institutional land uses, the average vehicle pass-by rate for a period and the pass-by, primary and diverted shares found at each surveyed site. Read here for LU 820 Shopping Center (>150k), weekday PM peak period."
type: dataset
obtained: true
retrieved: 2026-10-20
location:
  - kind: url
    value: https://www.ite.org/ITEORG/assets/File/Trip%20Generation%20Appendices%20PUBLISHED/Appendices/Pass-By%20Tables%20-%20Trip%20Generation%20Manual%2011th%20Ed.xlsx
    description: the workbook on ite.org, linked as "Pass-By Data and Rate Tables" from https://www.ite.org/tripgenappendices/; downloaded and hashed on 2026-10-20
artifacts:
  - sha256: 6a7983f3de0a2cd30dfa35d7bab869a93eef6961a14eb511e93c12c3e29527b1
    bytes: 143333
    media_type: application/vnd.openxmlformats-officedocument.spreadsheetml.sheet
    retrieved: 2026-10-20
    from: 0
    vault: none
    redistributable: false
---

Institute of Transportation Engineers, *Trip Generation Manual*, 11th edition, appendix
"Pass-By Tables", linked as "Pass-By Data and Rate Tables" on ITE's page "Trip Generation
Appendices", next to the vehicle and truck time-of-day workbooks. The workbook properties give
the creator as "Dell", created 11 August 2021 and last modified 10 September 2021.

Read 2026-10-20.
- **Structure.** The first sheet, "List of Land Uses with Vehicle Pass-By Rates and Data",
  says "Source: ITE Trip Generation Manual, 11th Edition" and lists one institutional land
  use (565) and the retail and service land uses from 813 to 945. Then come 38 sheets, one
  per land use and period, and a last sheet, "LIst of Sources" (so spelled), numbering the
  firms and bodies that supplied the surveys. Each land-use sheet is headed "Vehicle Pass-By
  Rates by Land Use" and gives the code, land use, setting, time period, "# Data Sites" and
  "Average Pass-By Rate". A table of "Pass-By Characteristics for Individual Sites" follows,
  with size, state or province, survey year, number of interviews, pass-by trip percent,
  non-pass-by trips split into primary, diverted and total percent, the adjacent street's
  peak-hour volume and a source number.
- **Not given:** how the average pass-by rate is formed from the site rows, or what the
  primary and diverted categories mean. The manual's text is not part of the workbook.
- **LU 820 Shopping Center (> 150k)**, sheet "820 - Shopping Center Wkdy", General
  Urban/Suburban, "Weekday PM Peak Period". "# Data Sites": "8 Sites with GLA between 150 and
  300k" and "16 Sites with GLA between 300 and 900k". "Average Pass-By Rate": "29% for Sites
  with GLA between 150 and 300k" and "19% for Sites with GLA between 300 and 900k". There is
  no rate for the code as a whole, and no Saturday sheet.

  The 24 site rows give GLA from 213 to 808 thousand sq ft. Their survey years are 1990 (1
  site), 1993 (2) and 1994 (21). The 8 sites of 150–300k have pass-by shares of 23 to 35%, and
  the 16 sites of 300–900k shares of 10 to 29%. Source 24, Raymond Keyes Associates,
  supplied 19 sites; 13, the International Council of Shopping Centers, 2; and 2, 33 and 34
  one each.

**Redistribution.** ITE material, © ITE; the page gives no licence for reuse, so
`redistributable: false`. No vault is configured, so `vault: none`.
