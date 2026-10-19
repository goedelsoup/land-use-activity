---
name: "Currans and Clifton (2015) — Using household travel surveys to adjust ITE trip generation rates"
description: "Three urban-context adjustments of ITE vehicle trips (mode shares by activity density, and two regressions) built from household travel surveys for Portland, Seattle and Baltimore, and checked against 195 establishment counts, 8 of them offices. Like NCHRP 758 it holds person trips at ITE's vehicle trips and changes only mode and occupancy. JTLU 8(1), 85–119. Read for the framework, the verification and its stated assumptions; the regression tables were not read."
type: paper
obtained: true
retrieved: 2026-10-19
location:
  - kind: url
    value: https://doi.org/10.5198/jtlu.2015.470
    description: DOI, as given in the article page's metadata
  - kind: url
    value: https://www.jtlu.org/index.php/jtlu/article/view/470
    description: open-access article page
  - kind: url
    value: https://www.jtlu.org/index.php/jtlu/article/download/470/528
    description: the article PDF, downloaded and hashed on 2026-10-19
artifacts:
  - sha256: 05d67f2010fa5525ba11ea9aeb912a7fb7a487e120f0cd9c4f83b899a863ff3a
    bytes: 320434
    media_type: application/pdf
    retrieved: 2026-10-19
    from: 2
    vault: none
    redistributable: false
---

Kristina M. Currans and Kelly J. Clifton, "Using household travel surveys to adjust ITE trip
generation rates", *Journal of Transport and Land Use* 8(1), 85–119, 2015.

**What was read.** The abstract, the framework (§3, pp. 88–89), the data sources (§4, pp.
89–90), the verification (§6, pp. 103–105, with Table 7) and the conclusions and limits (§7,
pp. 105–108). Tables 1–6, the household-survey summaries and the mode-share and occupancy
regressions themselves, were not read.

- **Framework, five steps (pp. 88–89).** Take ITE's vehicle trips; convert them to person trips;
  estimate the urban site's auto mode share and occupancy; reallocate the person trips to modes;
  use the adjusted vehicle trips. For ITE's data the paper assumes "a 100 percent automobile mode
  split and a vehicle occupancy ratio of one person per automobile" unless ITE reports otherwise.
- **The person-trip assumption (p. 107).** That assumption "implies a one-to-one direct
  adjustment between vehicle trips to person trips… For urban contexts, therefore, we assume that
  every person who comes by a mode other than a personal automobile equates to one fewer
  automobile trip to that establishment." The paper names this among the method's possible biases
  and does not test it.
- **Surveys.** The 2011 Oregon Household Activity Survey (Portland), the 2006 Puget Sound Regional
  Travel Survey (Seattle) and the 2001 NHTS add-on for Baltimore. P.m. peak period 4 to 6 p.m.
- **Verification data (§6.1).** 195 establishment counts from a 2011 Portland State study (Clifton
  et al. 2013), a Kimley-Horn California collection (Daisa et al. 2009) and recent ITE
  collections; 71% in the Portland region, 24% in California, the rest in Maryland and Vermont;
  about 86% at the p.m. peak hour of adjacent street traffic. Four land-use categories were
  tested: residential, office, restaurant and retail.
- **Table 7 (p. 105), normalized root-mean-squared error against the counts.** NRMSE is
  normalized by the range of observed values, so it is inflated where the sample or the range is
  small (p. 104). For ITE 710 general office, 8 points: Adjustment A (mode shares across activity
  density) 56%, B 68%, C 63%, against 109% for the ITE handbook (office category; pooled category
  50%, 44%, 63%). Across all 195 points: 28%, 27% and 22% against 110%. ITE's handbook remained
  the best estimate for 230 condominiums/townhouses, 850 supermarkets and 931 quality
  restaurants.
- **Licence.** Creative Commons Attribution–NonCommercial 3.0, per the article's first page. The
  PDF is hashed but not committed or vaulted.
