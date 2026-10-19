---
name: "ITE (2021) — Trip Generation Manual 11th edition, 200s Residential modal data plots"
description: "ITE's published appendix of person-trip and mode-specific (walk, transit, bicycle) trip-end data plots for the 200-series residential land uses, 11th edition, generated August 2021. Every page is General Urban/Suburban. Gives multifamily person-trip rates per dwelling unit, split by closeness to rail transit."
type: dataset
obtained: true
retrieved: 2026-10-19
location:
  - kind: url
    value: https://www.ite.org/ITEORG/assets/File/Trip%20Generation%20Appendices%20PUBLISHED/Modal/200s%20-%20Residential%20-%20Modal%20Data%20Plots.pdf
    description: the PDF on ite.org, downloaded and hashed on 2026-10-19
artifacts:
  - sha256: 54982526f70b7786d27527417a86a8af241c1af767310b2ff14a4498fc4ef381
    bytes: 917046
    media_type: application/pdf
    retrieved: 2026-10-19
    from: 0
    vault: none
    redistributable: false
---

Institute of Transportation Engineers, *Trip Generation Manual*, 11th edition, appendix "200s -
Residential - Modal Data Plots", 111 pages, one data plot per page, in the manual's page
format. The PDF metadata gives 18 August 2021 as creation date.

Read 2026-10-19. PDF page numbers.
- **Settings.** Every page gives Setting/Location: General Urban/Suburban. The file has no
  dense multi-use urban or center city core pages. Land uses: 215, 220, 221, 222, 223, 230,
  231, 252 and 253. The multifamily codes are split into "Close to Rail Transit" and "Not
  Close to Rail Transit"; the pages do not define the split.
- **Person trip ends per dwelling unit, weekday, one hour between 7 and 9 a.m. and between 4
  and 6 p.m.** (peak hour of adjacent street traffic):

  | Land use | Pages | a.m. studies | a.m. rate (range, SD) | p.m. studies | p.m. rate (range, SD) |
  |---|---|---|---|---|---|
  | 220 low-rise, not close to rail | 7–8 | 6 | 0.38 (0.31–0.86, 0.10) | 8 | 0.54 (0.45–1.00, 0.10) |
  | 221 mid-rise, not close to rail | 15–16 | 7 | 0.48 (0.21–0.68, 0.14) | 8 | 0.53 (0.38–1.00, 0.10) |
  | 221 mid-rise, close to rail | 31–32 | 5 | 0.58 (0.40–0.97, 0.19) | 5 | 0.70 (0.39–3.27, 0.83) |
  | 222 high-rise, not close to rail | 47–48 | 15 | 0.34 (0.16–1.28, 0.25) | 15 | 0.46 (0.12–1.26, 0.35) |
  | 222 high-rise, close to rail | 53–54 | 1 | 0.38 | 1 | 0.41 |

  Average sizes: 221 not close to rail 159 dwelling units a.m. and 148 p.m.; 221 close to rail
  163; 222 not close to rail 284. 221 not close to rail p.m.: 59% entering; fitted curve
  T = 0.49(X) + 5.76, R² 0.99. 221 close to rail p.m.: 31% entering; no fitted curve.
- **Mode-specific trip ends per dwelling unit**, 221 not close to rail, p.m. [pp. 20, 24, 28]:
  walk 0.06 (8 studies), transit 0.02 (4), bicycle 0.00 (7). 221 close to rail, p.m. [pp. 36,
  40, 44]: walk 0.12 (5), transit 0.01 (1), bicycle 0.00 (5).
- The pages do not say which sites these are, when they were counted, how person trips were
  counted, or the sites' occupancy. Study counts differ from page to page.
