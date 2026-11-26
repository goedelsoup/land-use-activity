---
name: "Palm Beach County (2022) — trip generation rates, updated with ITE TGM 11th edition"
description: "County traffic engineering table dated 25 July 2022 adapting ITE 11th-edition rates for local use: daily, AM and PM peak rates, directional splits and pass-by shares by land use."
type: report
obtained: true
retrieved: 2026-10-18
location:
  - kind: url
    value: https://discover.pbc.gov/engineering/traffic/PDF/Traffic%20Documents/Trip_Generation_Rates.pdf
    description: county table PDF, as read; downloaded again and hashed on 2026-10-20
artifacts:
  - sha256: 019bdf070b70d901cdb7d592178589ca9f0f86d36e75a54c3760b8fb72f1b725
    bytes: 447172
    media_type: application/pdf
    retrieved: 2026-10-20
    from: 0
    vault: none
    redistributable: false
---

Palm Beach County Engineering, "Trip Generation Rates", headed "updated with ITE TGM 11th
Edition", dated 25 July 2022.

This is a local adaptation. Some rates are rounded (210 daily is shown as "10"), and the
office rows are footnoted "Based on PBC analysis of ITE TGM data plots". The setting is not
stated.

Rows read:
- **210, single-family detached.** PM peak 0.94 per dwelling unit (63/37 split), AM 0.70.
  Read again 2026-10-20: the AM split is 26/74 and the daily rate is printed as "10".
- **710, general office (10k–250k sq ft).** Daily 10.84, AM 1.52, PM 1.44 per 1,000 sq ft.
- **820, shopping center (>150k sq ft).** Daily 37.01, AM 0.84, PM 3.40 per 1,000 sq ft GLA;
  24% pass-by.
  Read again 2026-11-10 for the splits. The row is printed "Shop Center (>150ksf)", unit
  "1000 S.F.": daily 37.01; pass-by 24%; AM in/out 62/38, rate 0.84; PM in/out 48/52, rate
  "3.4".

Read again 2026-11-11, from a copy fetched again whose hash matches the artifact, for the
industrial rows. Columns: daily rate, pass-by, AM in/out and rate, PM in/out and rate, all
per "1000 S.F.":
- **110, General Light Industrial.** 4.87; 10%; 88/12, 0.74; 14/86, 0.65.
- **140, Manufacturing.** 4.75; 10%; 76/24, 0.68; 31/69, 0.74.
- **150, Warehouse.** 1.71; 10%; 77/23, 0.17; 28/72, 0.18.
The table has no row for 130.

Read again 2026-10-20 for the institutional rows, rates per student (daily; AM peak hour with
in/out split; PM peak hour with in/out split), pass-by 0%:
- **520, Elementary School.** 2.27; 0.74, 54/46; 0.16, 46/54.
- **522, Middle/Junior School.** 2.1; 0.67, 54/46; 0.15, 48/52.
- **525, High School.** 1.94; 0.52, 68/32; 0.14, 48/52.
- **530, Private School (K-8).** 3.17, footnoted "Based on Daily to AM peak ratio for LUC 532
  (Private School (K-12)"; 1.01, 56/44; 0.26, 46/54.

Read again 2026-10-20 for the industrial row, per 1,000 sq ft (daily; pass-by; AM in/out and
rate; PM in/out and rate):
- **140, Manufacturing.** 4.75; 10%; 76/24, 0.68; 31/69, 0.74.

Read again 2026-10-20 for the multifamily rows, per dwelling unit (daily; pass-by; AM in/out
and rate; PM in/out and rate):
- **220, "Multifamily Low-Rise Housing upto 3 story (Apartment/Condo/TH)".** 6.74; 0%; 24/76,
  0.4; 63/37, 0.51.
- **221, "Multifamily Mid-Rise Housing 4-10 story (Apartment/Condo/TH)".** 4.54; 0%; 23/77,
  0.37; 61/39, 0.39.
Neither row names a rail-transit subcategory.

Read again 2026-10-20 for the fuel row. **"Gas Station w/Convenience Store"** gives no ITE
code; its unit column reads "FDOT FP, 1000 S.F.". Daily is "14.3*PM Trips", pass-by 61%, AM
50/50 with note f ("Use PM rates"), and PM 50/50 with the equation "12.3*FP+15.5*(X)". Note e
defines FP as fueling position and says to use both it and the store's size in the equation.

The table's columns are headed only "AM Peak Hour" and "PM Peak Hour", without saying whether
they are the adjacent street's or the generator's.

