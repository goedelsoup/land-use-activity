---
name: "Clifton, Currans and Muhs (2015) — Adjusting ITE's Trip Generation Handbook for urban context"
description: "Intercept surveys at 78 Portland-area establishments (2011), validated at 34 more (2012). Regressions of vehicle trip rates on built-environment measures; ITE over-predicted PM-peak vehicle trips at convenience markets by 195% and drinking places by 129%. JTLU 8(1), 5–29. Read in full, Table 9's raw coefficients included."
type: paper
obtained: true
retrieved: 2026-10-19
location:
  - kind: url
    value: https://doi.org/10.5198/jtlu.2015.378
    description: DOI (metadata confirmed via Crossref)
  - kind: url
    value: https://jtlu.org/index.php/jtlu/article/view/378
    description: open-access article page, as read on 2026-10-18
  - kind: url
    value: https://jtlu.org/index.php/jtlu/article/download/378/529
    description: the article PDF, downloaded and hashed on 2026-10-19
artifacts:
  - sha256: b3ffcb63a558ec4eedd44864be1d3e219d6308f6a55a0aba6d4e4d3785c2d7aa
    bytes: 1339180
    media_type: application/pdf
    retrieved: 2026-10-19
    from: 2
    vault: none
    redistributable: false
---

Kelly J. Clifton, Kristina M. Currans and Christopher D. Muhs, "Adjusting ITE's Trip
Generation Handbook for urban context", *Journal of Transport and Land Use* 8(1), 5–29, 2015.

- **Data.** An intercept survey at 78 establishments in the Portland region in 2011: high-turnover restaurants,
  convenience markets and drinking places. Validation at 34 more sites in April–May 2012: 10
  convenience stores, 12 bars and 12 restaurants.
- **Models.** There are nine single-measure models, each with adjusted R² of 0.76–0.77. Each
  uses one of the following:
  - activity density
  - number of transit corridors
  - number of high-frequency bus lines
  - employment density
  - lot coverage
  - length of bicycle facilities
  - rail transit within 0.5 mile
  - a retail and service employment index
  - intersection density

  The largest standardized coefficients are transit corridors (−0.153), high-frequency bus
  routes (−0.150) and activity density (−0.149). Every built-environment coefficient is
  negative.
- **Validation, weekday PM peak hour.**
  - Convenience markets: ITE over-estimated in all 10 cases, with a mean percentage error of
    195%. MSE was 1121 for ITE against 36–45 for the adjusted models.
  - Drinking places: ITE over-estimated in 11 of 12 cases, with a mean error of 129%. MSE was
    30 against 8–24.
  - Restaurants: ITE was about as accurate as the adjusted models, MSE 40 against 33–45.
- **Person trip rates across area types (§4.1, pp. 16–17, footnote 4).** The sample frame
  was segmented by k-means into five area types (Table 3: central business district 19,
  urban core neighborhoods 21, neighborhood and regional centers 16, suburban town centers 12,
  suburban areas 10). One-way ANOVA of the p.m. peak hour (5 to 6 p.m.) person trip rate
  "(trips per square foot of gross floor area)" across contexts failed to reject equal means
  in every case at 95 percent confidence: pooled F(4,73) = 0.62, p = 0.652; convenience stores
  F(4,21) = 1.86, p = 0.155; restaurants F(4,34) = 1.97, p = 0.121; drinking establishments
  F(2,10) = 1.98, p = 0.189; restaurants and drinking establishments F(4,47) = 1.07,
  p = 0.382. The authors read this as automobile and non-automobile trips being substitutes.
- **Equation 2 and Table 9 (pp. 21–23), read from the PDF.** The dependent variable is the
  adjustment, "Vehicle Trip Rate study – Vehicle Trip Rate ITE", not the rate itself. Rates are
  "vehicles per 1000 sq. ft. area" (Table 7). Each model is Adjustment = β0 +
  β1·DummyConvenience + β2·DummyRestaurant + β3·(one built-environment measure), estimated by
  ordinary least squares on the pooled weekday p.m. peak hour (5 to 6 p.m.), N = 78, with
  drinking places as the base case. Interactions were not significant and were left out.
  Table 9 gives β0, β1, β2, β3 and the standardized coefficient for each of models A to I:

  | Model | Measure (units, as Table 9 writes them) | Adj. R² | β0 | β1 | β2 | β3 | Std. |
  |---|---|---|---|---|---|---|---|
  | A | Number of transit corridors (count) | 0.77 | −4.31* | −25.48*** | 7.62*** | −0.09*** | −0.153 |
  | B | Activity density (residents and employees per 4047 square meters (1 acre)) | 0.77 | −3.41 | −26.19*** | 7.24*** | −0.07*** | −0.149 |
  | C | Number of high-frequency bus routes (count) | 0.77 | −3.62 | −26.07*** | 7.19*** | −0.05*** | −0.150 |
  | D | Employment density (employees per 4047 square meters (1 acre)) | 0.76 | −4.24* | −26.13*** | 7.15*** | −0.08** | −0.143 |
  | E | Lot coverage (%) | 0.76 | −0.86 | −26.60*** | 6.97** | −0.17** | −0.131 |
  | F | Length of bike facilities (miles) | 0.76 | −0.75 | −26.24*** | 7.55*** | −0.79** | −0.131 |
  | G | Retail and service employment index (count) | 0.76 | 0.64 | −26.04*** | 7.41*** | −3.29** | −0.141 |
  | H | Rail access (binary) | 0.76 | −5.19** | −24.31*** | 8.09*** | −3.99** | −0.116 |
  | I | Intersection density (number per 4047 square meters (1 acre)) | 0.76 | −2.20 | −26.85*** | 6.47** | −14.35** | −0.117 |

  \*\*\* p ≤ 0.01, \*\* p ≤ 0.05, \* p ≤ 0.1. Table 9 writes no unit for the coefficients.
- **Table 5, the measures over the 0.8 km (0.5 mile) buffer, for the 78 sites.** The paper
  says the models may not be valid outside these ranges.
  - A, transit bus/rail lines: average 24, range 0 to 112.
  - B, residents and employees per acre: average 34, range 7 to 164.
  - C, stops with headways under 15 minutes: average 47, range 0 to 244. Table 5 names this
    "Number of High-Frequency Transit Stops" and Table 9 "Number of high-frequency bus routes".
  - D, employees per acre: average 21, range 0.4 to 141.
  - E, lot coverage, in percent: average 28%, range 9% to 67%.
  - F, bike facilities, in miles: average 5.4, range 0.2 to 11.0.
  - G, the 1-to-5 retail and service index, averaged over the buffer: average 2.1, range 1.0 to 4.2.
  - H, a rail station within the buffer: 45%, No to Yes.
  - I, intersections per acre: average 0.22, range 0.01 to 0.56.

  Read again on 2026-11-13, from the hashed PDF. Table 5's data source for intersection density
  is the "Lines file (TIGER 2009)". The buffer is "a buffer area of 0.8-kilometer (0.5-mile)
  radius (Euclidean distance) from each establishment" (§3.4, p. 14), and "our analysis is
  limited to the range of characteristics of the observations in our sample, and thus the
  subsequent findings may not be valid for locations with values exceeding those in Table 5."
  The paper calls most of the measures "straightforward calculations from archived spatial
  data". It does not say what counts as an intersection: how many legs, or whether a dead end
  or a street's end is one.
- **Table 10, the 34 verification sites** (p. 23): intersection density averages 0.37, range
  0.09 to 0.64. That range runs above Table 5's 0.56.
- **The land uses and where the models are meant to apply** (pp. 10–11 and 25). The land uses
  are "(a) high-turnover (sit-down) restaurants (LU 932), (b) convenience markets (open
  24-hours) without gas stations (LU 851) and (c) drinking places (LU 925)", chosen "because they
  can be found in all area types". The discussion says: "Although this work is limited to only a
  few land-use types, the approach outlined here can be further verified or validated in other
  communities around the country and the approach expanded to include additional land-use
  types." It estimates no model for any other land use or hour.
- **Table 7, study against ITE rates.** The study's mean rates are 20.8, 4.9 and 12.3 for
  convenience markets (LU 851, N = 26), drinking places (LU 925, N = 13) and high-turnover
  restaurants (LU 932, N = 39). ITE's are 52.4, 11.3 and 11.2, so the differences are −31.6,
  −6.4 and 1.2.
- **The area in the rates, read 2026-10-21.** Equation 1 (p. 13) gives the study's vehicle
  trip rate, headed "Vehicle trips per 1000 sq. ft.", as observed persons in and out × the
  surveyed auto share ÷ the surveyed vehicle occupancy × 1 / "1000 Sq. Ft. Area". Table 7
  (p. 20) states the establishments' size as "Average gross floor area of establishment
  (square footage)": means 2529, 3197 and 1747 for LU 851, 925 and 932. The rate rows in the
  same table read "vehicles per 1000 sq. ft. area". §3.2 (p. 11): "Information on business
  square footage was collected directly from business managers where possible, and using
  regional building information data (RLIS) or estimating using the building footprint (for
  single-story establishments) from Google Earth"; most establishments "were under
  3,000-square-feet gross floor area". No vehicle rate in the paper is written per gross
  floor area in so many words.
- **Licence.** Creative Commons Attribution–NonCommercial 3.0, per the article's first page.
  The PDF is hashed but not committed or vaulted.
