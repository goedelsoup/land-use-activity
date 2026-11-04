---
name: "ITE (2021) — Trip Generation Manual 11th edition, 100s Industrial truck data plots"
description: "ITE's published appendix of truck trip-end data plots for the 100-series industrial land uses, 11th edition, generated August 2021, 89 pages, all General Urban/Suburban. Read here for the independent variables ITE uses for LU 110, LU 130 and LU 140."
type: dataset
obtained: true
retrieved: 2026-10-20
location:
  - kind: url
    value: https://www.ite.org/ITEORG/assets/File/Trip%20Generation%20Appendices%20PUBLISHED/Truck/100s%20-%20Industrial%20-%20Truck%20Data%20Plots.pdf
    description: the PDF on ite.org, linked from https://www.ite.org/tripgenappendices/; downloaded and hashed on 2026-10-20
artifacts:
  - sha256: 36d5794cc1ad29e5f8b5c069f7d2a0e3a2c3b6955fca1ec2cb19aebd1f41b1b7
    bytes: 610720
    media_type: application/pdf
    retrieved: 2026-10-20
    from: 0
    vault: none
    redistributable: false
---

Institute of Transportation Engineers, *Trip Generation Manual*, 11th edition, appendix "100s
- Industrial - Truck Data Plots", 89 pages, one data plot per page, in the manual's page
format. The PDF metadata give Transoft Solutions as author, title "IteTripGen Graph", created
18 August 2021.

Read 2026-10-20. PDF page numbers. Every page read gives Setting/Location: General
Urban/Suburban and truck trip ends only.
- **Land uses:** 110 (10 pages), 130 (5), 140 (15), 150 (10), 151 (5), 154 (5), 155 sort
  and non-sort (6 each), 156 (4), 157 (3), 170 (10), 180 (10).
- **LU 110 General Light Industrial** [pp. 1–10], read 2026-10-21 from a copy whose hash
  matches the artifact. Truck trip ends vs 1000 Sq. Ft. GFA (pp. 1–5) and vs Employees
  (pp. 6–10). Every page gives "Fitted Curve Equation: Not Given".

  | Period | Per 1,000 sq ft GFA: studies, average size, rate, range, SD, in/out | Per employee: studies, average employees, rate, range, SD, in/out |
  |---|---|---|
  | Weekday | 26, 21, 0.25, 0.00–3.51, 0.36, 50/50 | 26, 19, 0.29, 0.00–3.50, 0.43, 50/50 |
  | Street peak, 7–9 a.m. | 25, 22, 0.01, 0.00–1.59, 0.08, 60/40 | 26, 22, 0.02, 0.00–0.50, 0.05, 60/40 |
  | Street peak, 4–6 p.m. | 25, 21, 0.01, 0.00–0.15, 0.03, 50/50 | 26, 21, 0.01, 0.00–0.18, 0.03, 50/50 |
  | AM peak hour of generator | 26, 21, 0.03, 0.00–3.51, 0.19, 47/53 | 27, 21, 0.04, 0.00–0.67, 0.09, 47/53 |
  | PM peak hour of generator | 26, 21, 0.05, 0.00–0.67, 0.11, 52/48 | 27, 21, 0.06, 0.00–1.25, 0.14, 52/48 |

- **LU 130 Industrial Park** [pp. 11–15]: truck trip ends vs 1000 Sq. Ft. GFA, 3 studies,
  average 260. Weekday 0.57 per 1,000 sq ft. AM peak hour of generator 0.03, 67% entering;
  PM peak hour of generator 0.05, 38% entering. Read again 2026-11-04 from a copy whose hash
  matches the artifact, every page "Fitted Curve Equation: Not Given":

  | Period | Studies, average size, rate, range, SD, in/out |
  |---|---|
  | Weekday [p. 11] | 3, 260, 0.57, 0.35–0.83, 0.20, 50/50 |
  | Street peak, 7–9 a.m. [p. 12] | 3, 260, 0.04, 0.03–0.06, 0.02, 45/55 |
  | Street peak, 4–6 p.m. [p. 13] | 3, 260, 0.04, 0.01–0.07, 0.03, 38/62 |
  | AM peak hour of generator [p. 14] | 3, 260, 0.03, 0.02–0.05, 0.01, 67/33 |
  | PM peak hour of generator [p. 15] | 3, 260, 0.05, 0.04–0.07, 0.01, 38/62 |
- **LU 140 Manufacturing** [pp. 16–30]: truck trip ends vs 1000 Sq. Ft. GFA (pp. 16–20,
  18–19 studies, average 101), vs Employees (pp. 21–25, 17–18 studies, average 107), and vs
  Acres (pp. 26–30, 16–17 studies, average 17). Weekday 0.45 per 1,000 sq ft GFA (range
  0.00–5.50), 0.34 per employee, 2.80 per acre.

**Redistribution.** ITE material; no licence for reuse was read, so `redistributable: false`.
No vault is configured, so `vault: none`.
