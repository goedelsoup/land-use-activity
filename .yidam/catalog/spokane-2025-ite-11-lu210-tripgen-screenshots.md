---
name: "ITE Trip Generation Manual 11th ed., LU 210 and 221 statistics — ITETripGen screenshots in a Spokane trip generation letter"
description: "The Volkman PUD Subdivision Trip Generation & Distribution Letter (October 31, 2025), posted by the City of Spokane. Its appendix holds screenshots of ITE's ITETripGen web app showing the 11th-edition data statistics for Land Use 210 Single-Family Detached Housing, General Urban/Suburban, per dwelling unit: weekday, and the adjacent street's AM and PM peak hours; and the same three for Land Use 221 Multifamily Housing (Mid-Rise), Not Close to Rail Transit."
type: report
obtained: true
retrieved: 2026-10-20
location:
  - kind: url
    value: https://static.spokanecity.org/documents/projects/volkman-preliminary-long-plat-pud/volkman-preliminary-long-plat-pud-trip-generation-dist-letter.pdf
    description: the City of Spokane's copy of the letter, downloaded and hashed on 2026-10-20
artifacts:
  - sha256: 9c265619d96e867b4dd764d893ac6e9e522b51412d72e1ff49fa4ef13381ceaa
    bytes: 2537680
    media_type: application/pdf
    retrieved: 2026-10-20
    from: 0
    vault: none
    redistributable: false
---

*Volkman PUD Subdivision, Trip Generation & Distribution Letter*, dated October 31, 2025, a
25-page PDF posted by the City of Spokane with the Volkman preliminary long plat. The cover
is an image and was not read, so the firm is not named here. The letter says it used the
*Trip Generation Manual*, 11th edition, with LUC 210 Single-Family Detached Housing for the
project's homes, which it enters as 312 dwelling units.

Read 2026-10-20. PDF page 19 holds three screenshots of ITETripGen's "Graph Look Up", each with
the data source "Trip Generation Manual, 11th Ed", land use 210, "All Sites", setting General
Urban/Suburban, independent variable dwelling units and trip type vehicle. The screenshots
are low-resolution images. They were extracted at native resolution, enlarged and read by
eye. The "Data Statistics" panel of each:
- **Weekday, peak hour of adjacent street traffic, one hour between 7 and 9 a.m.** 192
  studies, 226 dwelling units on average. Average rate 0.70, range 0.27–2.27, standard
  deviation 0.24. Fitted curve Ln(T) = 0.91 Ln(X) + 0.12, R² 0.90. 25% entering, 75%
  exiting. Calculated for 312 units: 218 by the average rate, 210 by the curve.
- **Weekday, peak hour of adjacent street traffic, one hour between 4 and 6 p.m.** The
  number of studies reads as 200 or 208; the last digit cannot be told at this resolution.
  248 dwelling units on average. Average rate 0.94, range 0.35–2.98, standard deviation
  0.31. Fitted curve Ln(T) = 0.94 Ln(X) + 0.27, R² 0.92. 63% entering, 37% exiting.
  Calculated for 312 units: 293 by the average rate (185 in, 108 out), 290 by the curve.
- **Weekday.** 174 studies, 246 dwelling units on average, average rate 9.43, range
  4.45–22.61, standard deviation 2.13, Ln(T) = 0.92 Ln(X) + 2.68, R² 0.95, half entering.
  These match the [reproduced weekday page](ceqa-2024-ite-11-lu210-page-reproduction.md).

**LU 221, read 2026-10-20.** PDF page 22 holds three more screenshots: land use 221
Multifamily Housing (Mid-Rise), subcategory "Not Close to Rail Transit", General
Urban/Suburban, vehicle, dwelling units. Read the same way:
- **AM street peak, one hour between 7 and 9 a.m.** 30 studies, 173 dwelling units on
  average. Average rate 0.37, range 0.15–0.53, standard deviation 0.09. Fitted curve T =
  0.44(X) − 11.61, R² 0.91. 23% entering, 77% exiting. Calculated: 120 by the average rate,
  131 by the curve.
- **PM street peak, one hour between 4 and 6 p.m.** 31 studies. The average number of
  dwelling units reads as 169 or 199 and cannot be settled at this resolution. Average rate
  0.39, range 0.19–0.57, standard deviation 0.08. Fitted curve T = 0.39(X) + 0.34, R² 0.91.
  61% entering, 39% exiting. Calculated: 126 by the average rate (77 in, 49 out), 127 by the
  curve.
- **Weekday.** 11 studies, 201 dwelling units on average. Average rate 4.54, range
  3.76–5.40, standard deviation 0.51. Fitted curve T = 4.77(X) − 46.46, R² 0.93. Half
  entering. Calculated: 1,471 by the average rate, 1,499 by the curve.
The input in the query box is not legible on these three. By arithmetic, every calculated total fits 324
dwelling units for all three periods.

**Not held:** the printed manual pages, the generator peak hours and other settings.
**Also held, not read here:** later pages carry screenshots for other land uses, which by
OCR include 215, 220 and 945, and the letter's own trip tables. Those tables are the
consultant's application, not ITE data.

**Redistribution.** ITE data shown in a public document. No licence was read, so
`redistributable: false`. No vault is configured, so `vault: none`.
