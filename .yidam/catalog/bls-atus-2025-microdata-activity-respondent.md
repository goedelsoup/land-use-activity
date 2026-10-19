---
name: "BLS American Time Use Survey — 2025 Activity and Respondent microdata files"
description: "The public ATUS 2025 Activity file (one record per diary activity, with start time, duration, six-digit activity code and place code TEWHERE) and Respondent file (one record per respondent, with the final weight TUFINLWGT). Both zips downloaded, hashed and committed as fixtures of the atus-place-by-hour calculator."
type: dataset
obtained: true
retrieved: 2026-10-19
location:
  - kind: url
    value: https://www.bls.gov/tus/datafiles/atusact-2025.zip
    description: 2025 Activity file zip, downloaded
  - kind: url
    value: https://www.bls.gov/tus/datafiles/atusresp-2025.zip
    description: 2025 Respondent file zip, downloaded
  - kind: url
    value: https://www.bls.gov/tus/data.htm
    description: ATUS data files index, which links both
  - kind: url
    value: https://www.bls.gov/opub/copyright-information.htm
    description: BLS copyright page, as read, for the public-domain statement
artifacts:
  - sha256: 664314e9f0c7373534f10bb1450a1dfc2b50d04c7932ecfea090ff4a1c65bca3
    bytes: 1882541
    media_type: application/zip
    retrieved: 2026-10-19
    from: 0
    vault: none
    redistributable: true
  - sha256: 77566d2864f1b96412a46ceeee9ea53709bc191b092f3573af04c17b2d409873
    bytes: 429058
    media_type: application/zip
    retrieved: 2026-10-19
    from: 1
    vault: none
    redistributable: true
---

U.S. Bureau of Labor Statistics, American Time Use Survey, 2025 Activity file
(`atusact-2025.zip`) and 2025 Respondent file (`atusresp-2025.zip`). bls.gov refuses plain
scripted requests. Both zips were fetched with a browser user agent and the data page as
referrer, then hashed.

**Contents.** Each zip holds a comma-separated `.dat` file, SAS, SPSS and Stata readers,
and a short info file. The Activity info file says `atusact_2025.dat` "contains 30
variables and 114,151 observations". The Respondent info file says `atusresp_2025.dat`
"contains 175 variables and 6,146 observations". Both point to the 2025 interview data
dictionary for definitions.

**Variables read.**
- Activity file: TUCASEID, TUSTARTTIM (HH:MM:SS), TUACTDUR24 (minutes, truncated to the
  24-hour diary day), TRCODE (six-digit lexicon code) and TEWHERE (place or mode code). Its
  values are those in the [data dictionary](bls-atus-data-dictionary-2003-2025.md).
- Respondent file: TUCASEID, TUFINLWGT, TELFS (labor force status), TUDIARYDAY (diary
  day of the week) and TRHOLIDAY (holiday flag).

**Estimator.** The [ATUS User's Guide](bls-atus-users-guide-2026.md) gives the rules used
here:
- the final weight for 2021 and later is TUFINLWGT;
- participation is estimated as Σ fwgtᵢ Iᵢⱼ / Σ fwgtᵢ;
- the diary day runs from 4 a.m. to 4 a.m.;
- Appendix H maps the published major categories to lexicon codes, related travel included.

The guide gives no formula for the time-of-day table. The snapshot indicator used here,
that the spell covering the instant counts, was tested by reproducing Table A-3 (see the
calculator's README).

**Redistribution.** The BLS copyright page states that "everything that we publish, both in
hard copy and electronically, is in the public domain", except previously copyrighted
photographs and illustrations. It asks users to "cite the Bureau of Labor Statistics as the
source". Hence `redistributable: true`. The zips are committed unchanged as fixtures in
`crates/atus-place-by-hour/fixtures/`. No vault is configured, so `vault: none`.
