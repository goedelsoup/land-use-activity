---
name: "NCHRP Report 684 (2011) — Enhancing Internal Trip Capture Estimation for Mixed-Use Developments"
description: "TRB report by Bochner, Hooper, Sperry and Dunphy. It extends ITE's internal-capture method to AM and PM peaks, six land uses and walking proximity, using surveys at six mixed-use developments, and validates it against cordon counts at seven. Read in full from a county-hosted copy of the report PDF."
type: report
obtained: true
retrieved: 2026-10-18
location:
  - kind: url
    value: https://doi.org/10.17226/14489
    description: DOI (metadata confirmed via Crossref; ISBN 9780309281256)
  - kind: url
    value: https://nap.nationalacademies.org/catalog/14489
    description: NAP record, where TRB's blurb page 165014 now redirects
  - kind: url
    value: https://snohomishcountywa.gov/DocumentCenter/View/51967/G-16-NCHRP-Report-684-2011-PDF
    description: The copy read. Filed by Snohomish County, Washington as exhibit G-16 to a land-use case; its cover carries the county's exhibit stamp; downloaded again and hashed on 2026-10-20
artifacts:
  - sha256: a1e002a8fdcf54b9c7b806624276aa9b43091b4c0d386b81ed6eb02a27b7e4c1
    bytes: 9644620
    media_type: application/pdf
    retrieved: 2026-10-20
    from: 2
    vault: none
    redistributable: false
---

Brian S. Bochner, Kevin Hooper, Benjamin Sperry and Robert Dunphy,
*Enhancing Internal Trip Capture Estimation for Mixed-Use Developments*,
NCHRP Report 684, Transportation Research Board, 2011. The work was done as NCHRP Project 8-51.

**How it was read.** The copy is a 165-page PDF with a text layer. Its front matter, contents,
body and appendices A–F match the report as listed by NAP. Text was extracted with
`pdftotext`. Tables 99–102 were checked against a rendered image of report p. 86 and matched
cell for cell. The Excel estimator the report mentions was not obtained.

**What it holds.** Page numbers are the report's own.

- **Practice, pp. 1–2.** ITE's existing method, in the *Trip Generation Handbook* 2nd edition,
  covers only office, retail and residential, and only the PM peak, midday and "daily". Local
  agencies often use a flat policy reduction instead, typically 10%, and ranging from under
  5% to 25%.
- **Data, Ch. 3, pp. 30–86.** The project surveyed three mixed-use developments in AM and PM
  peaks:
  - Mockingbird Station, Dallas, May 2006;
  - Atlantic Station, Atlanta, July 2006;
  - Legacy Town Center, Plano, May 2007.

  It adds PM data from three mid-1990s Florida surveys: Country Isles, Village Commons and
  Boca del Mar. The six sites ranged from about 7 to 300 acres.
- **Tables 94–97, pp. 79–83.** Capture rates by land-use pair, for each site.
- **Tables 99–102, p. 86.** The proposed unconstrained capture rates for six uses: office,
  retail, restaurant, residential, cinema and hotel. Each rate is the share of a use's
  exiting trips bound for, or entering trips coming from, another use on site, AM and PM.
  The report says each is the highest rate seen for that pair at any site (p. 80).
- **Proximity, pp. 87–90, and Table 107, p. 99.** PM adjustment factors that lower capture
  rates as the walking distance between two uses grows, with a floor of 0.10. They cover 13
  of the 60 directional pairs (p. 89).
- **Procedure, pp. 90–103.** Six steps:
  1. Screen the site.
  2. Describe its uses and the walking distances between them.
  3. Estimate single-use ITE trips and convert them to person trips.
  4. Apply the unconstrained rates and proximity factors.
  5. Balance each pair by taking the smaller of its origin-end and destination-end
     estimates.
  6. Subtract internal trips and convert the external trips back to vehicles by mode.
- **Validation, Appendix F, pp. F-1–F-7.** Cordon counts at seven developments, compared with
  raw ITE, ITE's existing method and the new method (Table F-2, error statistics in F-3).

**Where the report contradicts itself.** These are held open, not resolved.

- **Validation error.** The summary (p. 3) says the method over-estimates external trips by
  about 1% on average, with about 13% absolute error and a 15% standard deviation. Table F-3
  gives −4%, 17 and 20. Appendix F's text says the estimates "all exceed the counts", which
  contradicts the negative sign in F-3 for the new method. A third set is in the Chapter 4
  conclusions (p. 107): "about half the estimation error of the existing ITE method (13%
  versus 23%, respectively), both of which are well below the error using just raw ITE trip
  generation rates (53%)". Only Appendix F states what its figures are computed over: the
  five developments with directional counts in both peaks, each site's error averaged
  (pp. F-2, F-5). The summary and p. 107 state no basis, and the report marks none of the
  three sets as superseded (re-read 2026-10-19).

**Table F-2, re-read 2026-10-20.** The copy was fetched again and hashed (PDF 1.6). F-2 gives,
for each development, the estimate divided by the count, for vehicles in and out in the AM
and PM peak hours, under four methods: the new method with and without the proximity
adjustment, ITE's existing method, and raw ITE rates. The new method with proximity gives
(AM in, AM out, PM in, PM out):

| Development | AM in | AM out | PM in | PM out |
|---|---|---|---|---|
| Mockingbird Station | .95 | .84 | 1.15 | 1.17 |
| Atlantic Station | .83 | .55 | .94 | 1.10 |
| Legacy Town Center | 1.00 | 1.08 | .95 | .95 |
| Boca Center | 1.08 | .86 | 1.22 | .87 |
| Mizner Center | 1.09 | .68 | .76 | 1.18 |
| Boca del Mar | | | .83 | |
| Southern Village | | | 1.03 | |

Boca del Mar's and Southern Village's counts are PM two-way totals, 2,187 and 1,336
vehicles, and their single ratios are printed in the "In" column. Appendix F's text says
"The average error shown is the simple sum of the percent deviations from the counts as
derived in Table F-2", and the absolute average error is "averaged over the five
developments". F-3 gives, for raw ITE, ITE's method, the new method with and without
proximity: average error +55%, +26%, −4% and 7%; absolute average error 55, 28, 17 and 17;
standard deviation 68, 34, 20 and 19. No licence was read, so `redistributable: false`. No
vault is configured, so `vault: none`.
- **Office capture rates.** The PM entering rates to office in Table 102 sum to 124%. The
  report addresses this (p. 102): they cannot all occur at once, and any total over 100% is
  scaled down.

**Steps 3, 4B and the capture total, re-read 2026-11-10** from the copy hashed above.
- **Rates, p. 97.** "The nationally accepted method of estimating site trip generation is to
  use ITE Trip Generation report (2) trip generation rates, equations, and data … However,
  local agencies may have special local rates they prefer to use. Locally determined rates
  accepted by the reviewing agency can also be used. The choice of trip generation
  rates/equations should be discussed with the review agency prior to preparing the
  estimates." The report names no edition or set.
- **Vehicle or person trips, p. 97.** "The recommended approach is to work in person trips
  rather than in vehicle trips, but the analyst can begin from vehicle trips and use mode
  split and vehicle occupancy to generate person trips. If the analyst wishes to work in
  assumed ITE conditions (no adjustments for mode split or vehicle occupancy), then it is
  workable to perform all calculations in this step (skipping Steps 3B and 3C) and all
  subsequent steps in vehicle trips. In this case, input mode split as 100% vehicle
  occupancy is 1.00".
- **Occupancy, pp. 97–98.** It "should be based on local data if possible": a survey of a
  similar mixed-use site, surveys of nearby similar land uses, or MPO data. "Do not use daily
  vehicle-occupancy rates." The report gives no default value.
- **Mode share of ITE data, p. 102.** "Limited observations within the ITE dataset point
  toward about 2% of the trips arriving by walking, bicycling, or transit. This would be a
  reasonable assumption to apply to ITE data."
- **Proximity, pp. 98–99.** The factors apply in the PM peak hour only: to residential at the
  trip origin end, and from office or residential to retail or restaurant at both ends.
  Table 107 gives, for distance d in feet: to residential, 1.23 − 0.0003 × d over 770–3,760
  ft; office or residential to retail or restaurant, 1.06 − 0.0003 × d over 190–1,524 ft
  and 1.52 − 0.0006 × d over 1,525–2,360 ft. Its footnotes: 1.00 below the lower limit and
  0.10 above the upper.
- **A total over 100%, pp. 102–103.** After the three reasons the "illogical" sums will not
  occur: "In the unlikely occurrence that the sum of internal trips should total over 100%
  of the total trip generation for a land use, it is recommended that the total internal
  trips be reduced to 100%, and the interchanges from the affected land use to other
  interacting land uses be proportionally reduced. This would not yield a total internal
  capture of 100 percent; rather, it would be one interchange and one direction that would
  be estimated to be 100%." The passage speaks of internal trips, not rates.

**Steps 5 and 6, re-read 2026-11-10** from the same copy, fetched again and matching the hash
above.
- **Balancing, pp. 99–100.** Step 5 compares "the corresponding cells of sub Tables 8-A(O)
  and 8-A(D) for each land use pair" and selects "the lower value", entered in Table 103, sub
  Table 4-A. It is done for two reasons, the second: "The total trips sent internally (i.e.,
  captured trips) from one use to another must equal the number being received at the other
  end of the trip. Both numbers must be the same."
- **Totals from the matrix, p. 100.** Step 6: "Column 2 of sub Table 9-A(D) is computed by
  summing the office column of sub Table 4-A of Table 103"; the exiting table 9-A(O) is
  filled the same way from 4-A's rows. "The external trips in Column 3 are the difference
  between the total and internal person trips in each row." Vehicle trips are then
  (external − transit − non-motorized) / occupancy.
- Neither step mentions the 100% cap of pp. 102–103, and the report gives no worked case in
  which the cap acts.
