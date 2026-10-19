---
name: "Handy, Shafizadeh and Schneider (2013) — California Smart-Growth Trip Generation Rates Study"
description: "Final report for Caltrans (CA13-1940; UCD-ITS-RR-13-58). Surveys at 30 California smart-growth sites found vehicle trips about half of ITE predictions, and a two-stage adjustment model was calibrated on 50 sites and re-estimated on 114 with Portland data. Read from the Caltrans PDF, model tables included."
type: report
obtained: true
retrieved: 2026-10-18
location:
  - kind: url
    value: https://dot.ca.gov/-/media/dot-media/programs/research-innovation-system-information/documents/final-reports/ca13-1940-finalreport-a11y.pdf
    description: Caltrans final report PDF, as read
  - kind: url
    value: https://itspubs.ucdavis.edu/publication_detail.php?id=2901
    description: UC Davis ITS record
artifacts:
  - sha256: 208ae8d66d63918df1e35d31d5adb03f5ec27b6d65ba0dc25fa403305a1b44c8
    bytes: 22921450
    media_type: application/pdf
    retrieved: 2026-10-19
    from: 0
    vault: none
    redistributable: false
---

Susan L. Handy (UC Davis), Kevan Shafizadeh (CSU Sacramento) and Robert Schneider (UC
Davis), *Final Report: California Smart-Growth Trip Generation Rates Study*. University of
California, Davis, for Caltrans, March 2013. Report numbers CA13-1940 and UCD-ITS-RR-13-58.

- **Survey.** Thirty California smart-growth locations were surveyed in spring 2012. Vehicle
  trips there were "on average, approximately half as high as predicted by standard ITE trip
  generation rates." Of person trips, 27% were on foot, 21% by transit and 3% by bicycle.
- **Existing tools.** At 22 sites, 10 multi-use and 12 infill, all of the existing adjustment
  methods tested performed better than unadjusted ITE rates.
- **Model.** A two-stage model was calibrated on 50 sites. The first stage builds a
  smart-growth factor from 8 variables:
  - residential population within 0.5 mile
  - jobs within 0.5 mile
  - distance to the CBD
  - average building setback
  - metered on-street parking within 0.1 mile
  - PM bus stops within 0.25 mile
  - PM train stops within 0.5 mile
  - share of site area in surface parking

  The second stage regresses an adjustment factor on that factor and on land-use dummies
  (office, coffee shop), plus a dummy for sites within 1 mile of a university. A follow-up
  phase added Clifton's 78 Portland sites to re-estimate the PM model.

**Model tables, read 2026-10-18** (Appendix F, Schneider, Shafizadeh and Handy 2013b; PDF pages
of the a11y file in brackets).
- **Dependent variable** [p. 310, Table 3]: ln(actual / ITE-estimated peak-hour vehicle trips).
  The PM ratio over 50 sites ranges 0.090–2.215, mean 0.583 (SD 0.356). The AM ratio over 46
  sites has mean 0.650 (SD 0.513).
- **Smart-growth factor (SGF)** [p. 311, Table 4]: one factor (principal axis factoring),
  applied to variables standardized by the 50 PM sites' means and SDs [p. 313, Table 6].

  | Variable | Weight | Mean | SD |
  |---|---|---|---|
  | Residential population within 0.5 mi (000s) | 0.099 | 9.718 | 6.811 |
  | Jobs within 0.5 mi (000s) | 0.324 | 24.351 | 29.899 |
  | Distance to CBD (mi) | −0.138 | 7.746 | 9.489 |
  | Average building setback (ft) | −0.167 | 76.020 | 115.644 |
  | Metered on-street parking within 0.1 mi (0/1) | 0.184 | 0.620 | 0.490 |
  | PM bus line stops within 0.25 mi | 0.227 | 43.420 | 50.836 |
  | PM train line stops within 0.5 mi | 0.053 | 6.820 | 12.141 |
  | Share of site in surface parking (0–1) | −0.080 | 0.063 | 0.124 |

- **Final OLS models** [p. 314, Table 7]. Coefficients, with p-values in brackets:

  | Term | AM (N 46) | PM (N 50) |
  |---|---|---|
  | SGF | −0.096 (0.397) | −0.155 (0.143) |
  | Office | −0.728 (0.003) | −0.529 (0.014) |
  | Coffee shop | −0.617 (0.101) | −0.744 (0.024) |
  | Multi-use | −0.364 (0.127) | −0.079 (0.705) |
  | Within 1 mi of a university | −1.002 (0.028) | −0.311 (0.278) |
  | Constant | −0.304 (0.018) | −0.491 (0.000) |
  | Adjusted R² | 0.294 | 0.290 |

  The multi-use dummy is estimated but set to zero in application. Residential is the base
  category.
- **Land-use mix of the PM sites** [p. 307, Table 2]: 20 mid-to-high-density residential, 12
  office, 3 coffee/donut, 11 multi-use, 3 retail and 1 restaurant.
- **Data sources of the model sites**: six sources. The 30 UC Davis 2012 sites are among them,
  alongside the Caltrans infill study (22), SANDAG (6), TCRP 128 (5), EPA MXD (3) and Fehr &
  Peers (2).
- **Worked example** [p. 318, Table 8]: the LA office site has SGF 1.723.
- **Validation** [p. 324, Table 12]: PM model output 0.28 against an observed ratio of 0.32 at
  that site. Across the validation sites the model is conservative, and observed trips mostly
  fall below the predicted ones.

**Portland follow-up** (the same PDF, appended).
- **Applicability criteria** [p. 346, Table 3]:
  - ITE codes residential 220, 222, 223, 230 and 232; office 710; restaurant 925 and 931;
    coffee/donut 936; "potentially applicable" to retail.
  - J > 4,000 and R > 6,900 − 0.1J within 0.5 mi.
  - At least 10 PM bus stop locations within 0.25 mi, or 5 train stop locations within 0.5 mi.
  - A bicycle facility within two blocks, or more than 50% sidewalk coverage.
- **Verification on 78 Portland sites** (Clifton et al. 2012 data): 39 restaurants (932), 26
  convenience markets (851) and 13 drinking places (925). Only 4 sites met every criterion.
  The original model beat ITE at 75% of the 20 most appropriate sites.
- **Re-estimation on 114 sites** (64 Portland, 50 California) [p. 354, Table 5, new SGF
  weights]: 0.129, 0.317, −0.064, −0.075, 0.282, 0.221, 0.111, −0.049, in the order above,
  standardized on the 114 sites' statistics.
- **Same specification refitted** [p. 355, Table 7]: SGF −0.174 (p 0.056), adjusted R² 0.158.
- **Final model** [p. 357, Table 10]: SGF −0.24 (p 0.001), office −0.85, coffee −1.20,
  residential −0.48, multi-use −0.62, convenience store −1.12, drinking place −0.99 (all
  p ≤ 0.002), university −0.19 (p 0.278), constant 0.03 (p 0.727). Adjusted R² 0.486.
- **Validation of the final model**: 27 held-out sites. 96% of model estimates were closer to
  actual than ITE, against 88% at restaurants.

**Person trips against ITE, read 2026-10-19** (Appendix E, UC Davis data collection; PDF pages of
the a11y file in brackets, hashed above).
- **Method** [pp. 214, 224]: door counts at every entrance to the targeted use, with people who
  did not access it removed, and intercept surveys allocating each door's count by mode.
  Automobile person trips divided by the site's surveyed car occupancy give its vehicle trips.
- **Table 8** [p. 224, report p. 40] sets, site by site and for each peak hour, actual total
  person trips against "ITE-estimated total person trips". Footnote 7: these "were calculated by
  multiplying the ITE-estimated vehicle trips by the average automobile occupancy for each
  site. This assumes that the ITE estimates are based sites with 100% automobile mode share."
  ITE vehicle trips use the 2008 (8th edition) rates; for ITE 710 the report's site tables
  give 1.55 a.m. and 1.49 p.m. per 1,000 sq ft, and the Discussion says percent occupancy of
  residential and office sites was accounted for [p. 316].
- **Nine ITE 710 offices**, in San Francisco and Oakland, have PM rows; eight have AM rows (Park
  Plaza has none). Actual and ITE-estimated total person trips, PM: 343 Sansome 333 / 488,
  Convention Plaza 491 / 541, Charles Schwab Building 401 / 848, Park Plaza 53 / 121, Park
  Tower 566 / 744, Oakland City Center 221 / 366, 180 Grand Avenue 143 / 316, Emery Station
  East 251 / 400, 181 Second Avenue 114 / 81. Checked against the page image.
- **Twelve residential sites**, ITE 222 (Pegasus, Argenta) and 223 (the rest): four in Los
  Angeles, three in Pasadena, two in Oakland, and one each in Emeryville, San Francisco and
  Sacramento [p. 201, report p. 17, Table 2 of Appendix E, "General Characteristics of Study Locations"; the page image was checked]. All twelve have AM rows; Pegasus has no PM row. Actual and
  ITE-estimated total person trips, AM then PM: Pegasus 136 / 109; Sakura Crossing 106 / 73,
  152 / 95; Argenta 89 / 71, 107 / 83; Fremont Building 50 / 25, 42 / 32; Artisan on 2nd
  62 / 44, 51 / 56; Terraces Apartment Homes 88 / 101, 85 / 130; Holly Street Village
  175 / 142, 185 / 185; Broadway Grand 72 / 50, 85 / 66; Archstone at Del Mar Station 98 / 86,
  102 / 113; The Sierra 121 / 97, 166 / 126; Terraces at Emery Station 159 / 34, 138 / 44;
  Victor on Venice 61 / 39, 76 / 50. Checked against the page image.
- **Table 2** [p. 201] also gives each site's residential units and occupancy, from property
  managers: Sakura Crossing 230 (96%), Artisan on 2nd 118 (96%), Victor on Venice 116 (95%),
  Pegasus 322 (96%), The Sierra 224 (98%), Archstone at Del Mar Station 235 (94%), Terraces at
  Emery Station 101 (100%), Holly Street Village 374 (95%), Broadway Grand 130 (82%), Terraces
  Apartment Homes 276 (94%), Argenta 187 (95%), Fremont Building 69 (96%). Its "Rail transit
  within 0.5 mi. (804 m)" column, rail meaning heavy, metro and light rail, is Yes at every
  apartment site but Victor on Venice. ITE use codes are the 8th edition's.
- **The text** [p. 223, report p. 39] reports only all-site weighted averages: ITE estimates of
  total person trips "were only 1.1 times higher than actual person-trips in the morning and
  1.3 times higher in the afternoon", and person-trip generation was "similar" to ITE's with
  adjustments. For vehicle trips at offices, ITE was 2.9 times actual in the morning and 3.2
  in the afternoon. No office-only person-trip average is stated.
