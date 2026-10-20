---
name: "City of Phoenix, Oregon (2023) — ITE 11th edition PM peak hour net new trips by land use"
description: "A five-page table posted by the City of Phoenix, Oregon, made in Excel in August 2023: for each ITE 11th-edition land use it gives the ITE average PM peak-hour trip rate, its unit, a pass-by reduction factor and the resulting net new trip rate."
type: document
obtained: true
retrieved: 2026-10-20
location:
  - kind: url
    value: https://www.phoenixoregon.gov/wp-content/uploads/2023/08/ITE-SDC-Table_SOTE.pdf
    description: the table PDF, downloaded and hashed on 2026-10-20
artifacts:
  - sha256: 3bb111910ebec195b840b7427ab274a8348f020b0caa2ef2f6f27e4e32d0cba6
    bytes: 161072
    media_type: application/pdf
    retrieved: 2026-10-20
    from: 0
    vault: none
    redistributable: false
---

"ITE Trip Generation Manual, 11th Edition — PM Peak Hour Net New Trips by ITE Land Use
Category", five pages posted by the City of Phoenix, Oregon. The file name is
"ITE-SDC-Table_SOTE", and the PDF metadata give Acrobat PDFMaker for Excel, author Catherine
Hansford, created 17 August 2023. The table itself names no author, agency or purpose.

Columns: "ITE Average PM Peak Hour Trip Rate¹" (a), unit, "Pass-By Trip Reduction Factor³"
(b), "Net New Trip Rate" (c = a × b), "Trip Length Adjustment Factor" (d, 1.00 in every row
read) and "Net New Trips" (e = c × d). Footnotes:
1. "P.M. Peak hour of the adjacent street system used unless not available".
2. "Indicates there were a limited number of studies for this land use (less than three) so
   data may not be reliable".
3. "The Pass-By Trip Reduction Factor reduces the Average Trip Rate based on weekday peak hour
   Pass-By trip percentages updated with the ITE Trip Generation Manual, 11th Edition".

No setting is stated.

Rows read, 2026-10-20:
- **820, "Shopping Center (150K-300K)".** 3.40 per 1,000 sf GLA; factor 0.71; net new 2.41.
- **820, "Shopping Center (300K-900K)".** 3.40 per "1,000 sf GFA" (so printed); factor 0.81;
  net new 2.75.
- **821, "Shopping Plaza (40-150K)".** 9.03 per 1,000 sf GLA; factor 0.60; net new 5.42.
- **822, "Strip Retail Plaza (<40K)".** 6.59 per 1,000 sf GLA; factor 1.00.
- **710, General Office Building.** 1.44 per 1,000 sf GFA; factor 1.00.

**Redistribution.** No licence statement was read, so `redistributable: false`. No vault is
configured, so `vault: none`.
