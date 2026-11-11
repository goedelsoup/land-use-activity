---
name: "NCHRP 8-51 Internal Trip Capture Estimation Tool (TTI spreadsheet, FDOT-hosted copy)"
description: "The Texas Transportation Institute's Excel estimator for NCHRP Report 684's method, with AM and PM sheets. Hosted by FDOT among its site-impact documents. Downloaded and its formulas read for how the step 4a cap is applied when several rows and columns exceed their totals."
type: dataset
obtained: true
retrieved: 2026-11-11
location:
  - kind: url
    value: https://www.fdot.gov/planning/systems/systems-management/systems-management-documents
    description: 'FDOT Systems Management Documents page, which lists the file as "SITE IMPACT: NCHRP 684 Excel"'
  - kind: url
    value: https://fdotwww.blob.core.windows.net/sitefinity/docs/default-source/planning/systems/systems-management/document-repository/site-impact/nchrp684332f33f4e71c435ca9e85735dcd6f346.xlsx?sfvrsn=f1016c88_5
    description: The copy read
artifacts:
  - sha256: b8cf3e8eda803bcafb2331462a7b37b5924ae96cf1c923be6f83187aa6530a08
    bytes: 76115
    media_type: application/vnd.openxmlformats-officedocument.spreadsheetml.sheet
    retrieved: 2026-11-11
    from: 1
    vault: none
    redistributable: false
---

"NCHRP 8-51 Internal Trip Capture Estimation Tool", an Excel workbook whose sheets end
"Estimation Tool Developed by the Texas Transportation Institute". NCHRP Project 8-51 is the
project that produced [NCHRP Report 684](nchrp-684-2011-internal-trip-capture.md). The file's
properties give the title "TxDOT Internal Trip Capture Estimator" and the creator "Ben
Sperry", one of the report's authors. They give a created date of 2007-08-27 and a modified
date of 2026-10-30. The modified date is most likely FDOT's re-save; the workbook names no
version.

Sheets: Page 1-A, Page 2-A (AM peak), Page 1-P, Page 2-P (PM peak), Table 7.1 and Table 7.2
(the unconstrained and adjusted capture rates for origins and destinations). Page 1 holds the
inputs and the summary tables (1 to 6). Page 2 converts vehicle trips to person trips
(Table 7), builds the internal matrix at origin and at destination (Table 8), and sums
internal and external trips (Table 9).

**How the cap is applied.** Read from Page 2-P's formulas; Page 2-A's are the same.

- The balanced matrix (O5:T10; rows are origins OFF, RETL, REST, ENT, RESD, HOTL, and the
  columns are destinations in the same order) takes the smaller of the origin and
  destination estimates for each cell, e.g. `=MIN(C18,C28)`.
- Each row's limit is its use's exiting person trips minus one, `V5 =IF(I8>0,I8-1,0)`. Each
  column's limit is its use's entering person trips minus one, `O12 =IF(E8>0,E8-1,0)`. The
  limit is therefore one trip below the total, not the total itself.
- Overages over the limit are listed for the six rows and then the six columns in one range
  (X5:X16), e.g. `X5 =IF(U5>V5,U5-V5,"")`. They are ranked jointly,
  `Y5 =IF(U5<=V5,"",RANK(X5,X$5:X$16,)+COUNTIF(X$5:X5,X5)-1)`, so the largest overage among
  all rows and columns gets rank 1, and a tie goes to the one listed first.
- A pass scales only the rank-1 line. If it is a row, every cell in that row is multiplied by
  limit over row sum. If it is a column, every cell in that column is multiplied by limit over
  column sum: `AB5 =IF($Y5=1,((($V5)/$U5)*O5),IF(Y$10=1,(((O$12)/O$11)*O5),O5))`.
- Overages are recomputed and re-ranked after each pass. There are five passes (column blocks
  AB, AO, BB, BO, CB). A line still over its limit after the fifth pass stays over.
- Page 1-P's Table 4-P internal matrix reads the fifth pass, rounded:
  `=ROUND('Page 2-P'!CB5,0)` and so on.

**Cells that read as slips.** These are recorded as written.

- In the first pass, the OFF column's condition tests `Y$10`, which is the HOTL row's rank.
  The other columns test their own ranks: `Y$12` for RETL through `Y$16` for HOTL, which
  would make OFF's `Y$11`.
- From the second pass on, the RESD column's ratio is `(AF$11)/AF$10`, which is the column sum
  over the HOTL-row cell, where the other columns use limit over sum (`AB$12/AB$11`). The same
  holds in AS, BF and CF.

The report's own text states the cap once, for a single use, and works no case where it
binds (see its catalog entry). The workbook is how its authors' institute implemented it.
