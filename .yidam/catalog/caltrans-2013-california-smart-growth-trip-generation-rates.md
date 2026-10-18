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
