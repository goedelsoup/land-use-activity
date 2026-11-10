# atus-travel-episodes

Calculator. **Built**, and run by `yidam run atus-travel-episodes`.

- **Source:** the ATUS 2017 and 2022 Activity and Respondent public microdata files
  ([catalog](../../.yidam/catalog/bls-atus-2017-2022-microdata-activity-respondent.md)),
  committed unchanged in `fixtures/` under BLS's own names. BLS publishes them in the public
  domain. Their sha256 digests are the catalog's artifacts.
- **Writes:** `.yidam/computed/atus-travel-episodes-2017-2022.yml`, a report rather than a
  signal table, plus the run receipt.
- **Licensed by:** [own-tabulations](../../.yidam/decisions/own-tabulations.yml).

For each year it computes the weighted mean, over persons 15+, of the number of travel
episodes in the diary day, with its work and purchasing parts, the travel minutes and the
share with no travel. It does this for all days, weekdays, and Saturdays, Sundays and
holidays, and gives the 2022/2017 ratio of each. The question it serves is how much of the
NHTS fall in daily trips from 2017 to 2022 a survey whose method did not change also shows.

## Method

- **Weight:** TUFINLWGT, which the [User's Guide](../../.yidam/catalog/bls-atus-users-guide-2026.md)
  prescribes for 2006–2019 and for 2021 and later (p. 39). **Estimator:** Σ fwgtᵢ xᵢ / Σ fwgtᵢ.
- **Travel episode:** an Activity-file record whose TRCODE begins 18. The guide gives each
  episode one purpose, mostly that of the activity after it, so a chained trip is one episode
  per stop (Exhibit 5.1). Work travel is 1805. Purchasing travel is travel in the Appendix H
  purchasing category, read through `atus_place_by_hour::category`.
- **Day types:** `atus_place_by_hour::DayType`, Table 4's columns.
- **se:** Kish's approximation, from the final weights' effective sample size. The
  replicate weights are not read, so it is a guide to size and not the published standard
  error.

## The gate

`tests/table1.rs` reproduces each year's catalogued Table 1 Total cells for purchasing goods
and services and for working and work-related activities: average hours per day and hours
for those engaged at two decimals, percent engaged at one. Both categories include related
travel, so the cells test the travel codes, the bridge and the weight together. It
reproduces 6 of 6 for 2017 ([release](../../.yidam/catalog/bls-atus-2017-results.md)) and 6
of 6 for 2022 ([release](../../.yidam/catalog/bls-atus-2022-results.md)). The binary
repeats the check at run time. On any mismatch it withholds the measures and writes the
mismatches as the report.
