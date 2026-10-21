---
name: "NCHRP Report 758 (2013) — Trip Generation Rates for Transportation Impact Analyses of Infill Developments"
description: "TRB report by Daisa, Schmitt, Reinhofer, Hooper, Bochner and Schwartz. It adjusts ITE vehicle trips for infill sites by converting them to person trips and back with mode-share and occupancy factors, and tests the method at 16 sites in Washington, D.C. and the Bay Area. Read from NAP's page images, tables checked by eye."
type: report
obtained: true
retrieved: 2026-10-18
location:
  - kind: url
    value: https://doi.org/10.17226/22458
    description: DOI (metadata confirmed via Crossref)
  - kind: url
    value: https://nap.nationalacademies.org/read/22458/chapter/1
    description: NAP OpenBook reader. No PDF is offered (pdf_avail false); pages are served as images at /books/22458/gif/<page>.gif
  - kind: url
    value: https://nap.nationalacademies.org/books/22458/gif/22.gif
    description: report p. 22 as a page image, downloaded and hashed on 2026-10-21
  - kind: url
    value: https://nap.nationalacademies.org/books/22458/gif/23.gif
    description: report p. 23 as a page image, downloaded and hashed on 2026-10-21
  - kind: url
    value: https://nap.nationalacademies.org/books/22458/gif/28.gif
    description: report p. 28 as a page image, downloaded and hashed on 2026-10-21
  - kind: url
    value: https://nap.nationalacademies.org/books/22458/gif/29.gif
    description: report p. 29 as a page image, downloaded and hashed on 2026-10-21
  - kind: url
    value: https://nap.nationalacademies.org/books/22458/gif/30.gif
    description: report p. 30 as a page image, downloaded and hashed on 2026-10-21
  - kind: url
    value: https://nap.nationalacademies.org/books/22458/gif/31.gif
    description: report p. 31 as a page image, downloaded and hashed on 2026-10-21
  - kind: url
    value: https://nap.nationalacademies.org/books/22458/gif/32.gif
    description: report p. 32 as a page image, downloaded and hashed on 2026-10-21
  - kind: url
    value: https://nap.nationalacademies.org/books/22458/gif/37.gif
    description: report p. 37 as a page image, downloaded and hashed on 2026-10-21
artifacts:
  - sha256: bed19a60570a7efe6be5cf230839d0787913d754b124a2b97616ba93143005ae
    bytes: 249403
    media_type: image/gif
    retrieved: 2026-10-21
    from: 2
    vault: none
    redistributable: false
  - sha256: 482db323cc5bcdb59142309061f2aab682f8140e2a8bcff514dfd33b0791a599
    bytes: 273629
    media_type: image/gif
    retrieved: 2026-10-21
    from: 3
    vault: none
    redistributable: false
  - sha256: f15e47f98f565a8bb44e98e42b3aa04a7800e37e383d468b63526f8b0cc92ce4
    bytes: 176429
    media_type: image/gif
    retrieved: 2026-10-21
    from: 4
    vault: none
    redistributable: false
  - sha256: 2f3d378daf7ce617e1ef2a588f91d193c28844df8a7dd9233118a5775b7aedf7
    bytes: 177335
    media_type: image/gif
    retrieved: 2026-10-21
    from: 5
    vault: none
    redistributable: false
  - sha256: 14e5bae0246a686c994e11b24886358981d721d9db8502192be1a1c76361acb7
    bytes: 217688
    media_type: image/gif
    retrieved: 2026-10-21
    from: 6
    vault: none
    redistributable: false
  - sha256: 7be29bc4b0e96185491d422a81199762efb04046090bbd05f77da12d77d3f2ac
    bytes: 304702
    media_type: image/gif
    retrieved: 2026-10-21
    from: 7
    vault: none
    redistributable: false
  - sha256: 7d1e9522f4ab4afae8c752f6f4c90729521cd822af748fdcd157d2237ba8545c
    bytes: 247890
    media_type: image/gif
    retrieved: 2026-10-21
    from: 8
    vault: none
    redistributable: false
  - sha256: 939fd0c339412d9ef84b74360f791398b43c1a294b7b438743efb0371ee867d1
    bytes: 201155
    media_type: image/gif
    retrieved: 2026-10-21
    from: 9
    vault: none
    redistributable: false
---

James M. Daisa, Michael Schmitt, Peter Reinhofer, Kevin Hooper, Brian Bochner and Luke Schwartz,
*Trip Generation Rates for Transportation Impact Analyses of Infill Developments*,
Transportation Research Board, 2013. ISBN 9780309283700.

**Series number.** NAP's own record for the book carries `alt_title: "NCHRP Report 758"`.
That settles what was earlier attested only by a Portland State/TREC poster.

**How it was read.** Report pages 1–46 were fetched as page images and OCR'd. Every table
used below was then read from the image, not the OCR. The Supplemental Technical Report
(pp. 47–91) was read only where noted below.

**What it holds.** Page numbers are the report's own.

- **The method, pp. 17–22.** It rests on one assumption: a land use generates about the same
  person trips per unit in a suburban and an urban context. Only the share made by car, and
  the persons per car, change. The adjustment takes four steps:
  1. Take ITE vehicle trips.
  2. Convert to person trips with baseline occupancy and non-auto share (Eq. 1).
  3. Apply the infill auto share (Eq. 2).
  4. Divide by infill occupancy (Eq. 3).

  The assumption's stated support is the planners' convention of a fixed floor area per
  employee, plus one test: 2000 Bay Area person trips per household across five density
  categories, found not significant (note 10). With no baseline data it recommends assuming
  zero non-auto trips and an occupancy of 1.02–1.05 (p. 23).
- **Context, pp. 19–21.** Infill qualifies by ITE/DWUT context zone, from suburban center
  (CZ-3) to urban core (CZ-6), and by transit. The site must be within ½ mile of rail, or
  ¼ mile of a bus route with headways of 15 minutes or less for at least 6 hours a day
  (note 12).
- **Table 4.3, p. 29.** Factors from the 2000 Bay Area Travel Survey, for general-urban and
  urban-center (GU/UC) zones. They cover ITE codes 223, 710, 820 and 932, AM and PM, near
  high-frequency bus or near rail. Table 5.6 (p. 35) repeats them and adds coffee and bagel
  shops, which use the office factors.
- **Table 5.1, p. 32.** The same factors from the MWCOG survey, for Washington, D.C. The
  text calls that survey 2008 and the table footnote 2004.
- **Tables 5.2–5.5, pp. 33–34.** Nine D.C. sites, counted in 2011: three residential, three
  office, two retail and one restaurant. Each table compares the method's prediction, the
  count, and ITE.
- **Table 5.7, p. 36.** Seven Bay Area sites from the Kimley-Horn Caltrans infill study.
- **Conclusion, pp. 37–38.** The sample is too small to validate the method. "In this
  research study, 14 sites were studied for four LUCs" (p. 38).
- **Supplemental Technical Report §7.1.2, p. 23.** "14 sites were ultimately selected from
  the candidate pool. Ten of the 14 locations represented urban infill developments (four
  residential, three office, two retail, and one restaurant site). The remaining four sites
  represented developments in suburban contexts for use as control sites." All 14 were
  counted in November 2011 (§7.2.1). So the 14 are the 2011 Washington-area sites, infill and
  control. They exclude the 7 Bay Area sites, and Tables 5.2–5.5 show 9 of the 10 infill
  sites, with three residential sites against the four named (re-read 2026-10-19).
- **Supplemental Technical Report §7.2.3, p. 23, and Appendix G, pp. 37–44 (read 2026-10-19).**
  Besides vehicle trips and occupancy, counters recorded "the number of people entering and
  exiting the site's building(s) regardless of their mode of access", and each person's mode,
  "only if all of the building access points were visible". The report prints no person-trip
  totals for the infill or the control sites, and compares only vehicle trips with ITE.
  Appendix G gives sample data sheets for two sites, both restaurants (sites 9 and 14). So the
  report holds no test of whether infill offices generate fewer person trips than suburban
  ones.

- **Supplemental Technical Report §7.1 and Appendices F–G, pp. 22–44 (read 2026-10-20).**
  All of pp. 47–91 were fetched again as page images and OCR'd, and Appendix F was read from
  the image. §7.1 says the team found "30 candidate sites", rejected five after November 2011
  field visits ("three residential, one office, and one restaurant") and replaced them with
  "one residential, two office, and two retail sites". Appendix F's table, footed Kimley-Horn
  and dated 10/12/2011, lists 32 candidates in three priority groups and totals them as 22
  residential, 1 retail, 7 office and 2 restaurant. It does not mark which were counted.
  Appendix G numbers only sites 9, a Jamaican restaurant at 1333 Rhode Island Avenue NE, and
  14, a BBQ restaurant in Fairfax, Virginia. No page of the supplement lists the 14 counted
  sites or names a fourth residential one.

**A misstatement in the report.** The summary (p. 2) and §5.4.3 (p. 34) say that for retail
the method's estimates are "two-thirds to three-quarters of the ITE estimates". Table 5.4
shows them 62–76% *below* ITE, which is one-quarter to one-third of it. The tables are
cited here, not that sentence.

**Read again 2026-10-21, for the land uses and hours the factors cover.** Report pp. 22–23,
28–32 and 37 were downloaded as page images and hashed (above), and read from the image.
- **Table 4.3, p. 29**, gives transit, walk/bicycle and vehicle occupancy for four codes:
  Multifamily Residential (ITE LUC 223), General Office (710), Retail/Shopping Center (820) and
  Quality (Sit-Down) Restaurant (932). Each has four columns: a.m. and p.m., within walking
  distance of a high-frequency bus stop and of a rail station. It has no column for a day.
  The text beside it says "The values in Table 4.3 are the p.m. peak hour adjustment
  factors", though the table prints a.m. columns as well.
- **Table 5.1, p. 32**, has the same layout, from the "2004 MWCOG HTS" (its footnote). Its
  residential rows are "Residential Case Study Sites (ITE LUC 220)". The others are 710, 820
  and Restaurant (ITE LUC 932). For 220 it gives:

  | LUC 220 | Bus a.m. | Bus p.m. | Rail a.m. | Rail p.m. |
  |---|---|---|---|---|
  | Transit | 27.3% | 24.0% | 32.5% | 27.7% |
  | Walk/bicycle | 11.3% | 13.4% | 12.9% | 15.8% |
  | Vehicle occupancy | 1.27 | 1.32 | 1.30 | 1.34 |

  So the report's residential factors are for 223 in the Bay Area table and for 220 in the
  D.C. table, not for both codes in either.
- **The hours, pp. 23, 28–30 and 37.** The extraction begins "with a linked-trip database of
  all daily travel" and keeps "records in which at least one trip end begins or ends during a
  defined peak hour of adjacent street traffic (a.m. and p.m.) from the daily set of trip
  records" (pp. 28–29). The minimum data-collection variant counts "Vehicles entering/exiting
  site during the a.m. or p.m. peak period of adjacent street traffic" (p. 23). Validation
  needs vehicle trips "during a 2- or 3-hour period typically encompassing the peak hour"
  (p. 30). The first reason given in the conclusion is "ability to estimate peak hour,
  directional-dependent variables" (p. 37). None of the pages read gives a factor for the
  whole day, or says the peak-hour factors hold for one.
