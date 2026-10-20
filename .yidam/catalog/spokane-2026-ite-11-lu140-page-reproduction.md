---
name: "ITE Trip Generation Manual 11th ed., LU 140 pages — reproduced in a Spokane trip generation letter"
description: "DCI Engineers' Trip Generation and Distribution Report for McKinstry Spokane Shop #2 (March 2026, revised April 2026), posted by the City of Spokane with a SEPA review. Appendix III reproduces the ITE 11th-edition description page for Land Use 140 Manufacturing and three ITETripGen prints of its weekday General Urban/Suburban rate pages, all per employee: weekday, and the adjacent street's AM and PM peak hours."
type: report
obtained: true
retrieved: 2026-10-20
location:
  - kind: url
    value: https://static.spokanecity.org/documents/business/commercial/sepa/b2603599sepa-mckinstry-spokane-shop-2/b2603599sepa-mckinstry-spokane-shop-2-trip-gen-dist-letter.pdf
    description: the City of Spokane's copy of the letter, downloaded and hashed on 2026-10-20
artifacts:
  - sha256: f139d5bc272e1dd25e0efee610d52f7f927b6c3f52a34f79867fa6c82bba9e4f
    bytes: 10719425
    media_type: application/pdf
    retrieved: 2026-10-20
    from: 0
    vault: none
    redistributable: false
---

DCI Engineers, *Trip Generation and Distribution Report, McKinstry Spokane Shop #2*, 9610 W
21st Avenue, Spokane, Washington, dated March 25, 2026 and revised April 8, 2026, prepared
for the City of Spokane. It is a 17-page PDF posted with the project's SEPA file. The project
is a single-storey building of about 94,000 sq ft with 60 employees. Coordinated with the city
and WSDOT, the letter models it as ITE Land Use 140 Manufacturing, with employees as the
independent variable.

Read 2026-10-20. PDF pages are given in brackets.
- **LU 140 description** [11]. It is the same printed page as the one in the [Whitestown
  appendix](whitestown-2025-ite-11-description-pages.md): p. 66, footer "Trip Generation
  Manual 11th Edition • Volume 3". It carries a text layer.
- **The rate pages** [12–14] are images: browser prints of itetripgen.org dated 4/7/26, with
  `edition=685` in the URL and the footer "Trip Gen Manual, 11th Edition • Institute of
  Transportation Engineers". They were read by OCR and checked against the page images. Each
  is "Vehicle Trip Ends vs: Employees", "Setting/Location: General Urban/Suburban".
  - **Weekday** [12]: 53 studies, 437 employees on average, 50% entering and 50% exiting.
    Average rate 2.51 per employee, range 1.15–8.05, standard deviation 0.96. Fitted curve
    Ln(T) = 0.89 Ln(X) + 1.68, R² = 0.93.
  - **Peak hour of adjacent street traffic, one hour between 7 and 9 a.m.** [13]: 37
    studies, 400 employees on average, 73% entering and 27% exiting. Average rate 0.32,
    range 0.03–0.94, standard deviation 0.18. Fitted curve T = 0.24(X) + 29.47, R² = 0.83.
  - **Peak hour of adjacent street traffic, one hour between 4 and 6 p.m.** [14]: 37
    studies, 334 employees on average, 37% entering and 63% exiting. Average rate 0.31,
    range 0.06–1.18, standard deviation 0.17. Fitted curve T = 0.21(X) + 33.45, R² = 0.90.
- **Not held:** the rate pages per 1,000 sq ft GFA, the generator peak hours, and other
  settings.
- **Also held, not drawn on here:** the letter's own trip estimates for the 60-employee
  building [3–5] and its trip distribution figures [15–17]. Those are the
  consultant's application, not ITE data.

**Redistribution.** The ITE pages are copyright material reproduced in a public document. No
licence was read, so `redistributable: false`. No vault is configured, so `vault: none`.
