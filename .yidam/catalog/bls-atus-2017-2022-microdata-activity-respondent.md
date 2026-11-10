---
name: "BLS American Time Use Survey — 2017 and 2022 Activity and Respondent microdata files"
description: "The public ATUS Activity files (one record per diary activity, with duration and six-digit activity code TRCODE) and Respondent files (one record per respondent, with the final weight TUFINLWGT) for 2017 and 2022. Downloaded in a browser by the maintainer, hashed and committed as fixtures of the atus-travel-episodes calculator."
type: dataset
obtained: true
retrieved: 2026-11-10
location:
  - kind: url
    value: https://www.bls.gov/tus/datafiles/atusact_2017.zip
    description: 2017 Activity file zip, downloaded
  - kind: url
    value: https://www.bls.gov/tus/datafiles/atusresp_2017.zip
    description: 2017 Respondent file zip, downloaded
  - kind: url
    value: https://www.bls.gov/tus/datafiles/atusact-2022.zip
    description: 2022 Activity file zip, downloaded
  - kind: url
    value: https://www.bls.gov/tus/datafiles/atusresp-2022.zip
    description: 2022 Respondent file zip, downloaded
  - kind: url
    value: https://www.bls.gov/opub/copyright-information.htm
    description: BLS copyright page, read for the 2025 files' entry, for the public-domain statement
artifacts:
  - sha256: b44a5c12680d44eccd4b74bbd2ea879bca47bd2eb04a1d67caab93c46fa97767
    bytes: 3548033
    media_type: application/zip
    retrieved: 2026-11-10
    from: 0
    vault: none
    redistributable: true
  - sha256: 6b435434a890d1508cb1ff2460d22513eaffdbe496c530af87be3e33149e428c
    bytes: 815872
    media_type: application/zip
    retrieved: 2026-11-10
    from: 1
    vault: none
    redistributable: true
  - sha256: c65dc462f1fe9132c4b07624e5e175e8bf09efec1419c9797d5c3f33856e68b1
    bytes: 2539589
    media_type: application/zip
    retrieved: 2026-11-10
    from: 2
    vault: none
    redistributable: true
  - sha256: 51fa57495816725cd27dfd35d79987b3c454fcb1938aefda25f0ec63b98789f4
    bytes: 630731
    media_type: application/zip
    retrieved: 2026-11-10
    from: 3
    vault: none
    redistributable: true
---

U.S. Bureau of Labor Statistics, American Time Use Survey, 2017 and 2022 Activity files
(`atusact_2017.zip`, `atusact-2022.zip`) and Respondent files (`atusresp_2017.zip`,
`atusresp-2022.zip`). The 2017 names use an underscore and the 2022 names a hyphen; both are
BLS's own. bls.gov refused this machine's requests with a 403, so the maintainer downloaded
the four zips in a browser and they were hashed as received.

**Contents.** Each zip holds a comma-separated `.dat` file, SAS, SPSS and Stata readers and
a short info file. The info files say:
- `atusact_2017.dat` "contains 30 variables and 199,894 observations";
- `atusresp_2017.dat` "contains 175 variables and 10,223 observations";
- `atusact_2022.dat` "contains 30 variables and 146,393 observations";
- `atusresp_2022.dat` "contains 175 variables and 8,136 observations".

**Variables read.**
- Activity file: TUCASEID, TUACTDUR24 (minutes, truncated to the 24-hour diary day) and
  TRCODE (six-digit lexicon code, whose first two digits are TUTIER1CODE).
- Respondent file: TUCASEID, TUFINLWGT, TUDIARYDAY (diary day of the week) and TRHOLIDAY
  (holiday flag).

**Estimator.** The [User's Guide](bls-atus-users-guide-2026.md) prescribes TUFINLWGT for
2006 through 2019 and for 2021 and later, so for both years, and the weighted mean
Σ fwgtᵢ xᵢ / Σ fwgtᵢ. The published figures these files reproduce are in the
[2017](bls-atus-2017-results.md) and [2022](bls-atus-2022-results.md) releases' Table 1.

**Redistribution.** The [2025 files' entry](bls-atus-2025-microdata-activity-respondent.md)
records the BLS copyright page's statement that what BLS publishes is in the public domain,
with a request to cite BLS. Hence `redistributable: true`. The zips are committed unchanged
as fixtures in `crates/atus-travel-episodes/fixtures/`. No vault is configured, so
`vault: none`.
