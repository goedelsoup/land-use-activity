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
    description: The copy read. Filed by Snohomish County, Washington as exhibit G-16 to a land-use case; its cover carries the county's exhibit stamp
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
- **Office capture rates.** The PM entering rates to office in Table 102 sum to 124%. The
  report addresses this (p. 102): they cannot all occur at once, and any total over 100% is
  scaled down.
