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
else), split by the TEWHERE place code of the spell they were in at hh:00. It does this for all
days, then separately for weekdays and for Saturdays, Sundays and holidays.
For weekdays it also gives, by the main job's major occupation (TRMJOCC1) and for all
employed persons, the weighted share whose spell at hh:00 is main-job work at the workplace.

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
- **Occupations:** TRMJOCC1 codes 1–10, employed meaning TELFS 1 or 2. Main-job work at
  the workplace is TRCODE 050101 with TEWHERE 2. Each cell gives its unweighted n.
- **Day types:** Table 4's two columns. A weekday is TUDIARYDAY 2–6 with TRHOLIDAY 0. A
  Saturday, Sunday or holiday is TUDIARYDAY 1 or 7, or TRHOLIDAY 1. The technical note
  says weekday estimates exclude holidays. Each day-type section applies the same estimator
  to that day type's respondents only.

## The gate

`tests/a3_2025.rs` reproduces every catalogued 2025 A-3 cell at one decimal: six hours by
five categories, 30 of 30. The binary repeats the same check at run time. On any mismatch
it withholds the splits and writes the mismatches as the report, as the decision requires.

The day-type definition is gated the same way, against the six 2025 Table 4 cells: percent
of employed persons who worked, at one decimal, and hours worked on days worked, at two.
For each of weekdays, Saturdays/Sundays/holidays and all days, it reproduces 6 of 6. Here
employed means TELFS 1 or 2, and worked means any minutes coded 0501, per the table's note
("work at main and other job(s)", travel excluded). Two alternatives miss. Counting all of
tier 05 gives 81.5% and 31.0%. Counting only 050101 and 050102 gives 8.01 and 5.40 hours.
A Table 4 mismatch withholds every split, the all-days ones too.

The occupation recode and the main-job scope are gated against 2025 Table 7, over all days.
The rows catalogued are Production and Transportation and material moving. The gate checks
11 cells: the six measures for each row, less Transportation's home-hours cell, which Table 7
suppresses. Percents are checked at one decimal and hours at two, and it reproduces 11 of
11. Main job means TRCODE 050101, at the workplace means TEWHERE 2, and at home means
TEWHERE 1. Counting all of 0501 misses. A Table 7 mismatch also withholds every split.
