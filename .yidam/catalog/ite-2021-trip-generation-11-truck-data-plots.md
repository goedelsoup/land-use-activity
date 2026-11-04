---
name: "ITE (2021) — Trip Generation Manual 11th edition, truck data plots for the 200s, 700s, 800s and 900s, with ITE's list of land uses that have them"
description: "ITE's published appendices of truck trip-end data plots for the residential, office, retail and services land uses, 11th edition, generated August 2021, all General Urban/Suburban, and the two-page list of every land use with a truck plot. Read here for LU 210, 710, 820 and 945, and for which of the corpus's land uses have no truck plot at all."
type: dataset
obtained: true
retrieved: 2026-11-04
location:
  - kind: url
    value: https://www.ite.org/ITEORG/assets/File/Trip%20Generation%20Appendices%20PUBLISHED/Truck/Land%20Uses%20with%20Truck%20Data%20Plots.pdf
    description: the list of land uses with truck plots, linked from https://www.ite.org/tripgenappendices/; downloaded and hashed on 2026-11-04
  - kind: url
    value: https://www.ite.org/ITEORG/assets/File/Trip%20Generation%20Appendices%20PUBLISHED/Truck/200s%20-%20Residential%20-%20Truck%20Data%20Plots.pdf
    description: the 200s residential truck plots, downloaded and hashed on 2026-11-04
  - kind: url
    value: https://www.ite.org/ITEORG/assets/File/Trip%20Generation%20Appendices%20PUBLISHED/Truck/700s%20-%20Office%20-%20Truck%20Data%20Plots.pdf
    description: the 700s office truck plots, downloaded and hashed on 2026-11-04
  - kind: url
    value: https://www.ite.org/ITEORG/assets/File/Trip%20Generation%20Appendices%20PUBLISHED/Truck/800s%20-%20Retail%20-%20Truck%20Data%20Plots.pdf
    description: the 800s retail truck plots, downloaded and hashed on 2026-11-04
  - kind: url
    value: https://www.ite.org/ITEORG/assets/File/Trip%20Generation%20Appendices%20PUBLISHED/Truck/900s%20-%20Services%20-%20Truck%20Data%20Plots.pdf
    description: the 900s services truck plots, downloaded and hashed on 2026-11-04
artifacts:
  - sha256: d8ca104da7870ce3069f4c51a52be856cc83d0da11dc66e88c306ab208f9d764
    bytes: 113257
    media_type: application/pdf
    retrieved: 2026-11-04
    from: 0
    vault: none
    redistributable: false
  - sha256: b21d72a1a2f36522404912fa6bb33ff940e55bade250bb2c863f74c70b8057c9
    bytes: 208772
    media_type: application/pdf
    retrieved: 2026-11-04
    from: 1
    vault: none
    redistributable: false
  - sha256: 031c809df226aa8398fbaa86447b64694749b3ab36391378b0a2ab108037fc7f
    bytes: 381444
    media_type: application/pdf
    retrieved: 2026-11-04
    from: 2
    vault: none
    redistributable: false
  - sha256: 61729405e5f3184c2e4ba320d65a32be939e33b01487345df6ef0dc9941e6709
    bytes: 686959
    media_type: application/pdf
    retrieved: 2026-11-04
    from: 3
    vault: none
    redistributable: false
  - sha256: 830ea7acd42585e93ccb3bd75d6bd32cefe7715e72c2054f2f9cae65b44a4b34
    bytes: 615820
    media_type: application/pdf
    retrieved: 2026-11-04
    from: 4
    vault: none
    redistributable: false
---

Institute of Transportation Engineers, *Trip Generation Manual*, 11th edition, the truck
data-plot appendices posted at https://www.ite.org/tripgenappendices/. The series PDFs carry
Transoft Solutions as author and were created 18 August 2021; the list was created 12
September 2021. One data plot per page, in the manual's page format. The 100s are a separate
entry, [ite-2021-trip-generation-11-industrial-truck-data-plots](ite-2021-trip-generation-11-industrial-truck-data-plots.md).
Every page read gives "Setting/Location: General Urban/Suburban" and "Truck Trip Ends vs:".
No page defines a truck.

Read 2026-11-04, PDF page numbers.

- **The list** ("Land Uses with Truck Trip Generation Data Plots", 2 pp.) names 110, 130,
  140, 150, 151, 154–157, 170 and 180; 210 and 254; 312 and 320; 565; 610, 620, 630 and
  640; 710, 712, 720 and 730; 812, 814, 816, 820, 840–843, 848, 850, 862, 881 and 890; 912,
  931–934, 941, 943, 945 and 950. It names no 215, 220, 221 or 520, and no 400s.
- **LU 210 Single-Family Detached Housing** [200s, p. 1]: the only 210 page. Truck trip ends
  vs dwelling units, weekday PM street peak (one hour between 4 and 6 p.m.), 1 study, 148
  dwelling units, rate 0.03, 50/50, "Caution – Small Sample Size". No weekday daily page.
- **LU 710 General Office Building** [700s, pp. 1–6]:

  | Period | Per 1,000 sq ft GFA: studies, average size, rate, range, SD, in/out, curve | Per employee: studies, average employees, rate, range, SD |
  |---|---|---|
  | Weekday | 7, 76, 0.10, 0.00–0.36, 0.10, 50/50, T = 0.05(X) + 3.67, R² 0.60 | 5, 58, 0.08, 0.00–0.18, 0.07 |
  | Street peak, 7–9 a.m. | 7, 85, 0.01, 0.00–0.05, 0.02, not available, T = 0.01(X) − 0.05, R² 0.51 | 4, 72, 0.00, 0.00–0.00, — |
  | Street peak, 4–6 p.m. | 8, 76, 0.01, 0.00–0.04, 0.01, 33/67, not given | 5, 58, 0.00, 0.00–0.00, — |

- **LU 820 Shopping Center (>150k)** [800s, pp. 31–40], per 1,000 sq ft GLA: weekday 4
  studies, average 538, rate 0.09, range 0.05–0.15, SD 0.04, 50/50, no curve; street peak
  7–9 a.m. 3 studies, 0.01; street peak 4–6 p.m. 4 studies, 0.00 (0.00–0.01), 86% entering;
  AM and PM generator peaks 0.01. Per employee (4 studies, average 818): weekday 0.06, range
  0.04–0.13, Ln(T) = 0.36 Ln(X) + 1.45, R² 0.72.
- **LU 945 Convenience Store/Gas Station** [900s, pp. 61–80], in subcategories. "GFA
  (2-4k)", truck trip ends vs vehicle fueling positions (pp. 61–64, 4 studies, average 13
  positions): only the street and generator peak hours, street peak AM 0.04 and PM 0.02, no
  weekday page. "None", vs employees (pp. 65–69, 29 studies, average 6): weekday 2.29, range
  0.29–7.60. "VFP (2-8)", vs 1,000 sq ft GFA (pp. 70–74, 25 studies, average 3): weekday
  5.20, range 0.69–12.18, SD 3.30. "VFP (9-15)" (pp. 75–79, 3 studies): weekday 4.45. "VFP
  (16-24)" (p. 80, 1 study): weekday 9.07.

**Redistribution.** ITE material; no licence for reuse was read, so `redistributable: false`.
No vault is configured, so `vault: none`.
