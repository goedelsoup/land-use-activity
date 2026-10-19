# atus-place-by-hour

Calculator. **Built**, and run by `yidam run atus-place-by-hour`.

- **Source:** the ATUS 2025 Activity and Respondent public microdata files
  ([catalog](../../.yidam/catalog/bls-atus-2025-microdata-activity-respondent.md)),
  committed unchanged in `fixtures/`. BLS publishes them in the public domain. Their
  sha256 digests are the catalog's artifacts.
- **Writes:** `.yidam/computed/atus-2025-place-by-hour.yml`, a report rather than a signal
  table, plus the run receipt.
- **Licensed by:** [own-tabulations](../../.yidam/decisions/own-tabulations.yml).

For each clock hour it computes the weighted share of persons 15+ in each Table A-3 major
category (working, purchasing, educational, leisure and sports, sleeping, and everything
else), split by the TEWHERE place code of the spell they were in at hh:00.

## Method

- **Weight:** TUFINLWGT. **Estimator:** Σ fwgtᵢ Iᵢⱼ / Σ fwgtᵢ. **Diary day:** 4 a.m. to
  4 a.m. All three come from the
  [User's Guide](../../.yidam/catalog/bls-atus-users-guide-2026.md), chapters 2 and 7.
- **Categories:** the guide's Appendix H bridge, related travel included.
- **Snapshot:** the spell with start ≤ hh:00 < start + TUACTDUR24. The guide states no
  formula for A-3. This rule was chosen because it reproduces A-3; taking the half hour
  instead does not (8 AM working comes out at 26.3, against 22.7 published).
- **Places:** ungrouped TEWHERE codes. Travel carries mode codes 12–21 and 99, and −1
  marks the codes TEWHERE is not collected for.

## The gate

`tests/a3_2025.rs` reproduces every catalogued 2025 A-3 cell at one decimal: six hours by
five categories, 30 of 30. The binary repeats the same check at run time. On any mismatch
it withholds the splits and writes the mismatches as the report, as the decision requires.
