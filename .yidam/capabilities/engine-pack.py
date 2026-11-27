"""engine-pack: the corpus's models, parameters and conformance fixtures, as city-engine reads them.

Writes $YIDAM_OUT/.yidam/computed/engine-pack.json against city-engine's
schema/engine-pack.schema.json (pack_format 1, as of city-engine 17c6271), and
$YIDAM_OUT/.yidam/computed/engine-pack-omissions.yml naming every parameter node and model left
out, with the reason. Standard library only; deterministic for a given input tree.

Two parts, held to one rule:
- Models and parameter sets are generated from the `parameter` class: every parameter node at
  `verified` or `inference` whose unit and distribution the schema can carry, grouped by the
  model it is a parameter-of and by its `parameter_set`. The generated half is traffic-design's,
  ported with its corpus-specific names and sets taken out.
- The schema's optional `source_terms` section is left out: the corpus has no emission or
  forcing term, only the activity such terms are per.
- Scenarios, fixtures and effects are curated below. The corpus holds them as prose, not as
  typed properties, so each entry quotes the text it rests on.
Every source the pack records, generated or curated, is checked as city-engine's check-spans
checks it: the span appears verbatim in the node file, a text carrying the tier's tag lies
within 600 bytes of it, and no span carries [open]. A curated entry that fails stops the run; a
generated parameter that fails is omitted and listed.

The method is in .yidam/decisions/engine-pack.yml.
"""

import json
import os
import re

CORPUS = ".yidam/corpus/"
REACH = 600  # city-engine crates/pack/src/spans.rs TIER_SPAN_REACH, bytes

# Corpus unit → schema unit, by spelling. A unit not here has no SI conversion in the engine,
# and its parameter is omitted rather than passed through. The map renames; it converts
# nothing, and the span stays the node's own text. Of the schema's units (city-engine
# 17c6271), these are the ones this corpus writes. What a count counts (line-stops, residents,
# jobs, land uses) stays in the parameter's name, not its unit. Clifton et al.'s rates come in
# on the GFA spelling their nodes now write (the area read as gross floor area, [inference]).
# Their per-measure slopes, a rate per unit of the measure, and trip ends per employee, student
# or fueling position have none, and are left out.
UNITS = {
    "dimensionless": "1",
    "percent": "%",
    "ft": "ft",
    "mi": "mi",
    "mile": "mi",
    "per ft": "1/ft",
    "persons per vehicle": "persons/veh",
    "ln ratio": "ln",
    "index": "index",
    "line-stops": "count",
    "thousand residents": "thousands",
    "thousand jobs": "thousands",
    "ln ratio per unit SGF": "ln/index",  # SGF is the source's index; see `sgf` below
    # city-engine 17c6271. GFA and GLA stay apart; the period stays in the parameter's name.
    "vehicle trip ends per 1,000 sq ft gross floor area": "1/(1000 ft^2 GFA)",
    "vehicle trip ends per 1,000 sq ft GFA": "1/(1000 ft^2 GFA)",
    "vehicle trip ends per 1,000 sq ft GLA": "1/(1000 ft^2 GLA)",
    "vehicle trip ends per dwelling unit": "1/dwelling",
    # phase truck-trip-ends: the same units; t_ in the name says trucks are counted.
    "truck trip ends per 1,000 sq ft gross floor area": "1/(1000 ft^2 GFA)",
    "truck trip ends per 1,000 sq ft GFA": "1/(1000 ft^2 GFA)",
    "truck trip ends per 1,000 sq ft GLA": "1/(1000 ft^2 GLA)",
    "truck trip ends per dwelling unit": "1/dwelling",
    # phase qrfm-household-trucks: the schema has no per-household unit. A household occupies
    # one dwelling, so the rate is per occupied dwelling; the model node says applying it to
    # vacant ones overstates. Destinations, not trip ends: the parameter keeps the source's.
    "commercial vehicle trip destinations per household": "1/dwelling",
    "sq ft": "ft^2",
    "acres": "acre",
    "land uses": "count",
    "minutes": "min",
    "hours a day": "h/d",
}

# model_family → the levels the model serves. Every family here is a site- or zone-level
# analytical procedure, so macro; a departure-time profile also feeds network loading, so meso.
FIDELITY = {
    "rate-table": ["macro"],
    "fitted-equation": ["macro"],
    "elasticity-adjustment": ["macro"],
    "person-trip-conversion": ["macro"],
    "internal-capture": ["macro"],
    "time-of-day-distribution": ["macro", "meso"],
}

# Parameter names the engine already binds by. None yet for this corpus; every parameter is
# named from its file stem.
NAMES = {}

# Sets the parameter class does not hold, by model. None.
CURATED_SETS = {}

# ── curated ───────────────────────────────────────────────────────────────────

HANDY = "model/handy-2013-smart-growth-adjustment.yml"
HANDY_RE = "model/handy-2013-re-estimated-pm-adjustment.yml"
NCHRP_758 = "model/nchrp-758-person-trip-conversion-adjustment.yml"

DENSITY = "built-environment-dimension/density.yml"
ACCESS = "built-environment-dimension/destination-accessibility.yml"
DIVERSITY = "built-environment-dimension/diversity.yml"
TRANSIT = "built-environment-dimension/distance-to-transit.yml"
DESIGN = "built-environment-dimension/design.yml"
VMT = "activity-measure/vehicle-miles-traveled.yml"
WALKING = "activity-measure/walking.yml"
TRIP_ENDS = "activity-measure/vehicle-trip-ends.yml"


def src(node, span, tier_span=None, note=None):
    s = {"node": node, "span": span}
    if tier_span is not None:
        s["tier_span"] = tier_span
    if note is not None:
        s["note"] = note
    return s


# Scenario parameters, named as city-engine's docs/scenario-kinds.md has them. The SGF is the
# index Handy's formulation defines, a weighted sum of standardized site measures, so `index`;
# a land-use dummy is 0 or 1, so `1`. Neither is a unit the nodes write, and the decision says
# so. A use the model has no coefficient for is its reference category and is left out:
# residential, in the 50-site PM model. The infill site's baseline occupancy is a range the
# report recommends, 1.02–1.05, with no value within it, so the site is run at each end.
HANDY_DUMMIES = "on the SGF and on four dummies: office, coffee"
HANDY_DUMMIES_TAG = "single uses only. [verified]"
SGF_AT_MEAN = "At a site of average smart-growth\n  character the SGF is zero."
SGF_AT_MEAN_TAG = "ITE for residential and exp(−1.020) ≈ 0.36 for office. [inference]"


def scenario_param(name, value, unit, tier, source):
    return {"name": name, "value": value, "unit": unit, "tier": tier, "source": source}


OFFICE = scenario_param("office", 1, "1", "verified",
                        src(HANDY, HANDY_DUMMIES, HANDY_DUMMIES_TAG, "An office site takes the office dummy as 1."))
SGF_ZERO = scenario_param("sgf", 0, "index", "inference",
                          src(HANDY, SGF_AT_MEAN, SGF_AT_MEAN_TAG,
                              "The SGF is a weighted sum of measures standardized on the calibration sites, so 0 at "
                              "their mean. The re-estimated model standardizes on its own 114 sites, so 0 is its mean "
                              "too."))

SCENARIOS = [
    {"id": "smart-growth-residential-site-at-mean-sgf", "kind": "smart-growth-site", "parameters": [SGF_ZERO]},
    {"id": "smart-growth-office-site-at-mean-sgf", "kind": "smart-growth-site", "parameters": [SGF_ZERO, OFFICE]},
    {"id": "los-angeles-office-site", "kind": "smart-growth-site", "parameters": [
        scenario_param("sgf", 1.723, "index", "verified",
                       src(HANDY, "Check: the LA office site has an SGF of 1.723,",
                           "0.28 against an observed 0.32.\n  [verified]",
                           "The report's Table 8, p. 318, the worked example.")),
        OFFICE]},
]

NCHRP_TAG = "[inference] This is arithmetic on the verified factors."
DC_OFFICE_NEAR_RAIL = [
    scenario_param("ite_land_use", 710, "1", "verified",
                   src(NCHRP_758, "The factors below are the report's PM-peak values for office (710) and retail (820), from",
                       "(220) from one. [verified]", "ITE general office.")),
    scenario_param("near_rail", 1, "1", "inference",
                   src(NCHRP_758, "For office near rail in D.C., the low end gives", NCHRP_TAG,
                       "The rail context, so the _rail factors.")),
]
OCC_RANGE = "occupancy of 1.02–1.05. [verified]"
for end, occ, span in (("low", 1.02, "the low end gives 1.02"), ("high", 1.05, "the high end gives 1.05")):
    SCENARIOS.append({"id": f"dc-office-near-rail-occ-base-{end}", "kind": "infill-site", "parameters": [
        *DC_OFFICE_NEAR_RAIL,
        scenario_param("occ_base", occ, "persons/veh", "verified",
                       src(NCHRP_758, span, OCC_RANGE,
                           f"The {end} end of the baseline occupancy the report recommends with no baseline "
                           "data, 1.02–1.05. It names no value within the range.")),
    ]})

AT_MEAN_SGF = "ITE for residential and exp(−1.020) ≈ 0.36 for office. [inference]"
AT_MEAN_SGF_NOTE = "PM peak, smart-growth factor at zero, its mean over the 50 calibration sites."
RATIO_NOTE = "A ratio of the adjusted to the ITE estimate of PM-peak vehicle trips, so of like counts."


def ratio_fixture(id_, model, sets, scenario, value, stated, tier, source):
    return {"id": id_, "finding": model, "kind": "derivation", "model": model, "parameter_sets": sets,
            "scenario": scenario, "measure": "ratio_to_ite_vehicle_trips",
            "target": {"value": value, "stated": stated, "unit": "1", "tier": tier, "source": source}}


FIXTURES = [
    ratio_fixture("handy-residential-at-mean-sgf", HANDY, ["caltrans-2013"],
                  "smart-growth-residential-site-at-mean-sgf", 0.61, "0.61", "inference",
                  src(HANDY, "The model then predicts PM vehicle trips at exp(−0.491) ≈ 0.61 of", AT_MEAN_SGF,
                      AT_MEAN_SGF_NOTE + " " + RATIO_NOTE)),
    ratio_fixture("handy-office-at-mean-sgf", HANDY, ["caltrans-2013"],
                  "smart-growth-office-site-at-mean-sgf", 0.36, "0.36", "inference",
                  src(HANDY, AT_MEAN_SGF, note=AT_MEAN_SGF_NOTE + " " + RATIO_NOTE)),
    ratio_fixture("handy-los-angeles-office", HANDY, ["caltrans-2013"],
                  "los-angeles-office-site", 0.28, "0.28", "verified",
                  src(HANDY, "≈ 0.28. That matches the report's PM output for the site, 0.28 against an observed 0.32.",
                      "0.28 against an observed 0.32.\n  [verified]",
                      "The LA office site's smart-growth factor is 1.723; the 0.32 is the count, not a target. "
                      + RATIO_NOTE)),
    ratio_fixture("handy-re-estimated-office-at-mean-sgf", HANDY_RE, ["caltrans-2013"],
                  "smart-growth-office-site-at-mean-sgf", 0.44, "0.44", "inference",
                  src(HANDY_RE, "exp(0.03 − 0.85) ≈ 0.44 of ITE, against ≈ 0.36 from the original model. [inference]",
                      note="PM peak, smart-growth factor at its sample mean of zero over the 114 sites. " + RATIO_NOTE)),
    ratio_fixture("nchrp-758-dc-office-near-rail-occ-base-low", NCHRP_758, ["table-5-1"],
                  "dc-office-near-rail-occ-base-low", 0.45, "0.45", "inference",
                  src(NCHRP_758, "the low end gives 1.02 × (1 − 0.356 − 0.125) / 1.17 ≈ 0.45", NCHRP_TAG,
                      "Baseline occupancy 1.02 and zero baseline non-auto trips. " + RATIO_NOTE)),
    ratio_fixture("nchrp-758-dc-office-near-rail-occ-base-high", NCHRP_758, ["table-5-1"],
                  "dc-office-near-rail-occ-base-high", 0.47, "0.47", "inference",
                  src(NCHRP_758, "the high end gives 1.05 × (1 − 0.356 − 0.125) / 1.17 ≈ 0.47.", NCHRP_TAG,
                      "Baseline occupancy 1.05 and zero baseline non-auto trips. " + RATIO_NOTE)),
]

PORTLAND = "Portland, transit corridors, high-frequency bus routes and activity density all lowered"
PORTLAND_TAG = "vehicle trip rates, and ITE over-predicted at convenience markets by 195%. [verified]"

# An elasticity goes out as a magnitude in unit "1", relative, its basis naming the measure it is
# taken against. A magnitude is given only where the corpus's estimates of it agree, or as one
# effect per estimate where they do not, the corpus holding neither as governing. The site trip
# end effects are log ratios and per-measure slopes, and carry none. Each magnitude is checked
# against the effect-estimate node it restates (ESTIMATES, below).
DENSITY_VMT = "pathway/density-reduces-vmt.yml"
ACCESS_VMT = "pathway/destination-accessibility-reduces-vmt.yml"
DENSITY_UNIT = "elasticity of household or individual VMT with respect to household/population density"
SIGN_ONLY = "The magnitude is in density-decreases-vmt-ewing-cervero-2010 and -stevens-2017, which disagree."
DESIGN_VMT = "pathway/design-reduces-vmt.yml"
DESIGN_WALK = "pathway/design-increases-walking.yml"
DESIGN_UNIT = "elasticity of household or individual VMT with respect to intersection/street density"
FOUR_WAY_UNIT = ("elasticity of household or individual VMT with respect to the percentage of intersections "
                 "that are four-way")
DESIGN_SIGN_ONLY = ("The magnitude is in design-decreases-vmt-ewing-cervero-2010 and -stevens-2017, −0.12 and "
                    "−0.14, which the corpus holds as two estimates and neither as governing.")


def elasticity(value, basis):
    return {"value": value, "unit": "1", "relative": True, "basis": basis}


EFFECTS = [
    {"id": "density-decreases-vmt", "cause": DENSITY, "mechanism": "pathway/density-reduces-vmt.yml",
     "measure": VMT, "sign": "decrease", "tier": "verified",
     "source": src("pathway/density-reduces-vmt.yml", "The sign is agreed.",
                   "weighted average across 9 studies is −0.04. [verified]", SIGN_ONLY)},
    {"id": "density-decreases-vmt-ewing-cervero-2010", "cause": DENSITY, "mechanism": DENSITY_VMT,
     "measure": VMT, "sign": "decrease",
     "magnitude": elasticity(-0.04, f"{DENSITY_UNIT}; weighted average of 9 studies, 1 controlling for "
                                    "self-selection (Ewing and Cervero 2010, Table 3)"),
     "tier": "verified",
     "source": src(DENSITY_VMT, "weighted average across 9 studies is −0.04. [verified]",
                   note="The simple average, against which the meta-regression's −0.22 is about five times "
                        "larger. The corpus holds neither as governing; see density-decreases-vmt-stevens-2017.")},
    {"id": "density-decreases-vmt-stevens-2017", "cause": DENSITY, "mechanism": DENSITY_VMT,
     "measure": VMT, "sign": "decrease",
     "magnitude": elasticity(-0.22, f"{DENSITY_UNIT}; meta-regression controlling for self-selection and "
                                    "publication bias (Stevens 2017, as reprinted in Ewing and Cervero 2017, "
                                    "Table 1, column D)"),
     "tier": "verified",
     "source": src(DENSITY_VMT, "self-selection and publication bias, gives −0.22. [verified]",
                   note="Read through Ewing and Cervero's reprint, not Stevens's own tables. The corpus holds "
                        "neither this nor the 2010 average as governing; see "
                        "density-decreases-vmt-ewing-cervero-2010.")},
    {"id": "destination-accessibility-decreases-vmt", "cause": ACCESS,
     "mechanism": ACCESS_VMT, "measure": VMT, "sign": "decrease",
     "magnitude": elasticity(-0.20, "elasticity of household or individual VMT with respect to job accessibility "
                                    "by auto; the weighted average of 5 studies (Ewing and Cervero 2010, Table 3) "
                                    "and the meta-regression controlling for self-selection and publication bias "
                                    "(Stevens 2017, as reprinted in Ewing and Cervero 2017, Table 1, column D) "
                                    "agree"),
     "tier": "verified",
     "source": src(ACCESS_VMT, "Stevens's corrected meta-regression gives −0.20",
                   "for job access by auto, the same figure. [verified]",
                   "Job accessibility by auto, not distance to downtown. For distance to downtown the two "
                   "disagree, −0.22 and −0.63, and the second rests on 3 studies; neither is exported.")},
    {"id": "design-decreases-vmt", "cause": DESIGN, "mechanism": DESIGN_VMT,
     "measure": VMT, "sign": "decrease", "tier": "verified",
     "source": src(DESIGN_VMT, "The sign is agreed for intersection density.",
                   "studies, none controlling for self-selection, is −0.12. [verified]", DESIGN_SIGN_ONLY)},
    {"id": "design-decreases-vmt-ewing-cervero-2010", "cause": DESIGN, "mechanism": DESIGN_VMT,
     "measure": VMT, "sign": "decrease",
     "magnitude": elasticity(-0.12, f"{DESIGN_UNIT}; weighted average of 6 studies, none controlling for "
                                    "self-selection (Ewing and Cervero 2010, Table 3)"),
     "tier": "verified",
     "source": src(DESIGN_VMT, "studies, none controlling for self-selection, is −0.12. [verified]",
                   note="Intersection density, not the four-way share, whose effects are "
                        "design-four-way-share-decreases-vmt-*. The corpus holds neither this nor the "
                        "meta-regression's −0.14 as governing; see design-decreases-vmt-stevens-2017.")},
    {"id": "design-decreases-vmt-stevens-2017", "cause": DESIGN, "mechanism": DESIGN_VMT,
     "measure": VMT, "sign": "decrease",
     "magnitude": elasticity(-0.14, f"{DESIGN_UNIT}; meta-regression controlling for self-selection and "
                                    "publication bias (Stevens 2017, as reprinted in Ewing and Cervero 2017, "
                                    "Table 1, column D)"),
     "tier": "verified",
     "source": src(DESIGN_VMT, "gives −0.14. [verified]",
                   note="Read through Ewing and Cervero's reprint, not Stevens's own tables. The corpus holds "
                        "neither this nor the 2010 average as governing; see "
                        "design-decreases-vmt-ewing-cervero-2010.")},
    {"id": "design-increases-walking", "cause": DESIGN, "mechanism": DESIGN_WALK,
     "measure": WALKING, "sign": "increase",
     "magnitude": elasticity(0.39, "elasticity of walking with respect to intersection/street density, walking "
                                   "being walk trip counts in some studies and the probability or share of "
                                   "walking in others, pooled; weighted average of 7 studies, 2 controlling for "
                                   "self-selection (Ewing and Cervero 2010, Table 4)"),
     "tier": "verified",
     "source": src(DESIGN_WALK, "intersection/street density is 0.39 over 7 studies, 2 controlling for",
                   "largest of any variable in their Table 4. [verified]",
                   "The walking estimate against intersection density. It is not an elasticity of walk trips "
                   "alone. The four-way share has the opposite sign, −0.06 over 5 studies; see "
                   "design-four-way-share-decreases-walking.")},
    {"id": "design-four-way-share-decreases-vmt-ewing-cervero-2010", "cause": DESIGN, "mechanism": DESIGN_VMT,
     "measure": VMT, "sign": "decrease",
     "magnitude": elasticity(-0.12, f"{FOUR_WAY_UNIT}; weighted average of 3 studies, 1 controlling for "
                                    "self-selection (Ewing and Cervero 2010, Table 3)"),
     "tier": "verified",
     "source": src(DESIGN_VMT, "For the share of intersections that are four-way the two give −0.12 (3 studies, 1",
                   "controlling for self-selection) and −0.06. [verified]",
                   "The four-way share, not intersection density. Neither source says how many legs make an "
                   "intersection. The corpus holds neither this nor the meta-regression's −0.06 as governing; "
                   "see design-four-way-share-decreases-vmt-stevens-2017.")},
    {"id": "design-four-way-share-decreases-vmt-stevens-2017", "cause": DESIGN, "mechanism": DESIGN_VMT,
     "measure": VMT, "sign": "decrease",
     "magnitude": elasticity(-0.06, f"{FOUR_WAY_UNIT}; meta-regression controlling for self-selection and "
                                    "publication bias (Stevens 2017, as reprinted in Ewing and Cervero 2017, "
                                    "Table 1, column D)"),
     "tier": "verified",
     "source": src(DESIGN_VMT, "controlling for self-selection) and −0.06. [verified]",
                   note="Read through Ewing and Cervero's reprint, not Stevens's own tables. Against the 2010 "
                        "average the corrected figure halves; the corpus holds neither as governing. See "
                        "design-four-way-share-decreases-vmt-ewing-cervero-2010.")},
    {"id": "design-four-way-share-decreases-walking", "cause": DESIGN, "mechanism": DESIGN_WALK,
     "measure": WALKING, "sign": "decrease",
     "magnitude": elasticity(-0.06, "elasticity of walking with respect to the percentage of intersections that "
                                    "are four-way, walking being walk trip counts in some studies and the "
                                    "probability or share of walking in others, pooled; weighted average of 5 "
                                    "studies, 1 controlling for self-selection (Ewing and Cervero 2010, Table 4)"),
     "tier": "verified",
     "source": src(DESIGN_WALK, "The share of four-way intersections has the opposite sign, −0.06 over 5 studies. [verified]",
                   note="The sign is the opposite of the pathway's: the pathway is carried by intersection "
                        "density, and a larger four-way share goes with slightly less walking.")},
    {"id": "land-use-mix-vmt-sign-disputed", "cause": DIVERSITY, "mechanism": "pathway/land-use-mix-reduces-vmt.yml",
     "measure": VMT, "sign": "mixed", "tier": "verified",
     "source": src("pathway/land-use-mix-reduces-vmt.yml",
                   "This is the one D for which the two meta-analyses disagree on the sign.",
                   "self-selection. [verified]",
                   "−0.09 uncontrolled; +0.03 and +0.11 controlling for self-selection.")},
    {"id": "mixed-uses-decrease-external-trip-ends", "cause": DIVERSITY,
     "mechanism": "pathway/mixed-uses-internalize-trips.yml", "measure": TRIP_ENDS, "sign": "decrease",
     "tier": "verified",
     "source": src("pathway/mixed-uses-internalize-trips.yml",
                   "the site produces fewer external vehicle trip ends than the sum of its uses' single-use",
                   "rates. [verified]")},
    {"id": "activity-density-decreases-site-trip-ends", "cause": DENSITY,
     "mechanism": "pathway/urban-context-reduces-vehicle-trip-generation.yml", "measure": TRIP_ENDS,
     "sign": "decrease", "tier": "verified",
     "source": src("pathway/urban-context-reduces-vehicle-trip-generation.yml", PORTLAND, PORTLAND_TAG)},
    {"id": "transit-service-decreases-site-trip-ends", "cause": TRANSIT,
     "mechanism": "pathway/urban-context-reduces-vehicle-trip-generation.yml", "measure": TRIP_ENDS,
     "sign": "decrease", "tier": "verified",
     "source": src("pathway/urban-context-reduces-vehicle-trip-generation.yml", PORTLAND, PORTLAND_TAG,
                   "Transit corridors and high-frequency bus routes are the transit measures; the pathway files "
                   "them under distance to transit.")},
]

# The effect-estimate nodes each magnitude restates. The value must be the node's magnitude and
# the tier its standing, or the run stops.
ESTIMATES = {
    "density-decreases-vmt-ewing-cervero-2010":
        ["effect-estimate/density-reduces-vmt-ec2010-household-population-density.yml"],
    "density-decreases-vmt-stevens-2017":
        ["effect-estimate/density-reduces-vmt-ec2017-household-population-density.yml"],
    "design-decreases-vmt-ewing-cervero-2010":
        ["effect-estimate/design-reduces-vmt-ec2010-intersection-street-density.yml"],
    "design-decreases-vmt-stevens-2017":
        ["effect-estimate/design-reduces-vmt-ec2017-intersection-street-density.yml"],
    "design-increases-walking":
        ["effect-estimate/design-increases-walking-ec2010-intersection-street-density.yml"],
    "design-four-way-share-decreases-vmt-ewing-cervero-2010":
        ["effect-estimate/design-reduces-vmt-ec2010-four-way-intersection-share.yml"],
    "design-four-way-share-decreases-vmt-stevens-2017":
        ["effect-estimate/design-reduces-vmt-ec2017-four-way-intersection-share.yml"],
    "design-four-way-share-decreases-walking":
        ["effect-estimate/design-increases-walking-ec2010-four-way-intersection-share.yml"],
    "destination-accessibility-decreases-vmt":
        ["effect-estimate/destination-accessibility-reduces-vmt-ec2010-job-accessibility-by-auto.yml",
         "effect-estimate/destination-accessibility-reduces-vmt-ec2017-job-accessibility-by-auto.yml"],
}

# ── the graph ─────────────────────────────────────────────────────────────────


def unescape(s):
    return re.sub(r"\\(.)", lambda m: {"t": "\t", "n": "\n", "r": "\r"}.get(m.group(1), m.group(1)), s)


def read_graph():
    path = os.environ.get("YIDAM_GRAPH")
    if not path:
        raise SystemExit("engine-pack: $YIDAM_GRAPH not set; the step's reads must admit the corpus nodes")
    nodes = {}
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            if line.startswith("#"):
                continue
            f = [unescape(x) for x in line.rstrip("\n").split("\t")]
            if f[0] == "node":
                nodes[short(f[1])] = {"class": f[2], "label": f[3], "props": {}, "links": []}
            elif f[0] == "prop":
                kind, raw = f[3], f[4]
                value = int(raw) if kind == "int" else float(raw) if kind == "float" else raw
                nodes[short(f[1])]["props"][f[2]] = value
            elif f[0] == "link":
                nodes[short(f[1])]["links"].append((f[3], f[4], f[5], f[6] == "true"))
    return nodes


def short(path):
    return path[len(CORPUS):] if path.startswith(CORPUS) else path


_bodies = {}


def body(node):
    if node not in _bodies:
        with open(CORPUS + node, "rb") as fh:
            _bodies[node] = fh.read()
    return _bodies[node]


# ── span checking, as city-engine's check-spans does it ───────────────────────


def positions(haystack, needle):
    out, i = [], haystack.find(needle)
    while i >= 0:
        out.append(i)
        i = haystack.find(needle, i + 1)
    return out


def span_problem(source, tier):
    """None if the source holds; else what is wrong. `tier` None means either tag will do."""
    try:
        text = body(source["node"])
    except FileNotFoundError:
        return f"{source['node']} is not in the input tree"
    span = source["span"]
    governing = source.get("tier_span", span)
    if "[open]" in span or "[open]" in governing:
        return "a span carries [open]"
    at = positions(text, span.encode())
    if not at:
        return f"span not verbatim: {span!r}"
    gov = positions(text, governing.encode())
    if not gov:
        return f"tier_span not verbatim: {governing!r}"
    if not any(abs(s - g) <= REACH for s in at for g in gov):
        return f"tier_span more than {REACH} bytes from its span: {governing!r}"
    tags = [f"[{tier}]"] if tier else ["[verified]", "[inference]"]
    if not any(t in governing for t in tags):
        return f"governing text carries no {' or '.join(tags)}: {governing!r}"
    return None


def cited(pack):
    for m in pack["models"]:
        yield f"{m['node']} formulation", m["formulation"], None
        for s in m["parameter_sets"]:
            for p in s["parameters"]:
                yield from cited_param(f"{m['node']}#{s['id']}/{p['name']}", p)
    for s in pack["scenarios"]:
        for p in s["parameters"]:
            yield from cited_param(f"scenario/{s['id']}/{p['name']}", p)
    for e in pack["effects"]:
        yield f"effect/{e['id']}", e["source"], e["tier"]
    for f in pack["fixtures"]:
        t = f["target"]
        yield f"fixture/{f['id']}/target", t["source"], t["tier"]
        if "band_source" in t:
            yield f"fixture/{f['id']}/band", t["band_source"], t["tier"]
        if "source" in f.get("tolerance", {}):
            yield f"fixture/{f['id']}/tolerance", f["tolerance"]["source"], None


def cited_param(location, p):
    yield location, p["source"], p["tier"]
    if "valid_range" in p:
        yield location + "/valid_range", p["valid_range"]["source"], p["valid_range"]["tier"]


# ── generated: models and parameter sets ──────────────────────────────────────


def raw_line(text, prop):
    """The `prop: value` line of a node's properties block, as the file writes it."""
    m = re.search(rb"^  " + prop.encode() + rb": .*$", text, re.M)
    return m


def value_span(text, props):
    """The verbatim properties text from the first to the last of `props`."""
    found = [raw_line(text, p) for p in props]
    if not all(found):
        return None
    start = min(m.start() for m in found)
    end = max(m.end() for m in found)
    return text[start:end].decode().strip()


def tag_span(text, tier, span):
    """The first line carrying [tier] within reach of the span, cut through the tag. The first,
    because a parameter node's description opens with the sentence that states the value."""
    tag = f"[{tier}]".encode()
    anchor = text.find(span.encode())
    for i in positions(text, tag):
        line_start = text.rfind(b"\n", 0, i) + 1
        cut = text[line_start:i + len(tag)].decode().strip()
        if len(cut) >= 3 and abs(text.find(cut.encode()) - anchor) <= REACH:
            return cut
    return None


def catalog_stem(links):
    for rel, raw, _, _ in links:
        if rel == "cites" and "/catalog/" in raw:
            return os.path.splitext(os.path.basename(raw))[0]
    return None


def set_id_from_catalog(stem):
    """A catalog stem through its year — `weidmann-1993-transporttechnik-…` → `weidmann-1993`."""
    m = re.match(r"^(.*?-(?:19|20)\d\d[a-z]?)(?:-|$)", stem)
    return m.group(1) if m else stem


def slug(text):
    """`Table I` → `table-i`; the signs kept, so `e = +0.02` and `e = −0.02` stay apart."""
    text = text.replace("+", " plus ").replace("−", " minus ")
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def parameter(path, node):
    """(model, set key, set label, entry) or (None, reason)."""
    props, links = node["props"], node["links"]
    models = [short(resolved) for rel, _, resolved, ok in links if rel == "parameter-of" and ok]
    if len(models) != 1:
        return None, f"parameter-of resolves to {len(models)} models"
    model = models[0]
    tier = props.get("standing")
    if tier not in ("verified", "inference"):
        return None, f"standing is {tier or 'unstated'}"
    unit = UNITS.get(props.get("unit"))
    if unit is None:
        return None, f"unit {props.get('unit')!r} has no engine unit"
    stem = os.path.splitext(os.path.basename(path))[0]
    model_stem = os.path.splitext(os.path.basename(model))[0]
    name = stem[len(model_stem) + 1:] if stem.startswith(model_stem + "-") else stem
    year = re.search(r"-((?:19|20)\d\d)$", name)
    if year and year.group(1) in str(props.get("parameter_set", "")):
        name = name[:year.start()]  # `tau-2000` in the `2000 body-force` set is its `tau`
    name = NAMES.get(path) or name.replace("-", "_")
    if not re.fullmatch(r"[a-z][a-z0-9_]*", name):
        return None, f"name {name!r} does not fit the schema's pattern"

    dist = props.get("distribution")
    entry = {"name": name, "symbol": props["symbol"]} if "symbol" in props else {"name": name}
    text = body(path)
    if dist == "point" and "value" in props:
        entry["value"] = props["value"]
        span = value_span(text, ["value"])
    elif dist == "normal" and "value" in props and "spread" in props:
        entry["distribution"] = {"kind": "normal", "mean": props["value"], "sd": props["spread"]}
        span = value_span(text, ["value", "spread"])
    elif dist == "uniform" and "lower" in props and "upper" in props:
        entry["distribution"] = {"kind": "uniform", "min": props["lower"], "max": props["upper"]}
        span = value_span(text, ["lower", "upper"])
    elif dist == "observed-range" and "lower" in props and "upper" in props:
        # Only where the node says the range was observed; a uniform or a valid range is not one.
        entry["distribution"] = {"kind": "observed-range", "min": props["lower"], "max": props["upper"]}
        span = value_span(text, ["lower", "upper"])
    elif dist == "swept" and "value" in props and "lower" in props and "upper" in props:
        entry["value"] = props["value"]
        span = value_span(text, ["value"])
    else:
        return None, f"distribution {dist} without the values the schema needs for it"
    if span is None:
        return None, "its values are not on lines of their own"
    governing = tag_span(text, tier, span)
    if governing is None:
        return None, f"no [{tier}] within {REACH} bytes of its value"
    entry.update({"unit": unit, "tier": tier, "source": src(path, span, governing)})
    if dist == "swept":
        range_span = value_span(text, ["lower", "upper"])
        entry["valid_range"] = {"min": props["lower"], "max": props["upper"], "tier": tier,
                                "source": src(path, range_span, tag_span(text, tier, range_span),
                                              "The range the authors swept in simulation, not a calibration.")}
    problem = span_problem(entry["source"], tier)
    if problem is None and "valid_range" in entry:
        problem = span_problem(entry["valid_range"]["source"], tier)
    if problem:
        return None, problem

    named = props.get("parameter_set")
    stem_c = catalog_stem(links)
    if named:
        key, label = slug(named), f"{named} ({stem_c})" if stem_c else named
    elif stem_c:
        key, label = set_id_from_catalog(stem_c), stem_c
    else:
        return None, "no parameter_set and no cited catalog entry to name its set"
    return (model, key, label, named is not None, entry), None


def formulation(model, node):
    text = body(model)
    lines = [l.strip() for l in node["props"].get("formulation", "").splitlines() if l.strip()]
    if not lines:
        return None, "no formulation"
    # The first line, governed by the first tag near it; failing that, the first tagged line,
    # which carries its own tag.
    first = lines[0].split("[open]")[0].strip()
    tagged = []
    for l in lines:
        hits = [l.index(t) + len(t) for t in ("[verified]", "[inference]") if t in l]
        if hits and "[open]" not in l[:min(hits)]:
            tagged.append(l[:min(hits)])
    for cut in tagged:
        s = src(model, first, None if cut == first else cut)
        if span_problem(s, None) is None:
            return s, None
    if tagged and span_problem(src(model, tagged[0]), None) is None:
        return src(model, tagged[0]), None
    return None, "no formulation line carries [verified] or [inference]"


def models(graph, omitted):
    sets = {}  # model → key → {"label", "named", "params": {name: (path, entry)}}
    loose = {}  # model → [(path, entry)] from parameters with no parameter_set
    for path in sorted(p for p, n in graph.items() if n["class"] == "parameter"):
        result, reason = parameter(path, graph[path])
        if result is None:
            omitted["parameters"].append({"node": path, "reason": reason})
            continue
        model, key, label, named, entry = result
        s = sets.setdefault(model, {}).setdefault(key, {"label": label, "named": named, "params": {}})
        if entry["name"] in s["params"]:
            omitted["parameters"].append({"node": path, "reason": f"set {key} already has {entry['name']}"})
            continue
        s["params"][entry["name"]] = (path, entry)
        if not named:
            loose.setdefault(model, []).append((key, path, entry))

    # A parameter with no parameter_set, in a model that has named sets, is common to them.
    for model, items in loose.items():
        named_keys = [k for k, s in sets[model].items() if s["named"]]
        if not named_keys:
            continue
        for key, path, entry in items:
            del sets[model][key]["params"][entry["name"]]
            for k in named_keys:
                if entry["name"] in sets[model][k]["params"]:
                    omitted["parameters"].append({"node": path, "reason": f"set {k} already has {entry['name']}"})
                else:
                    sets[model][k]["params"][entry["name"]] = (path, entry)
        for key in [k for k, s in sets[model].items() if not s["params"]]:
            del sets[model][key]

    for model in sorted(p for p, n in graph.items() if n["class"] == "model"):
        if model not in sets and model not in CURATED_SETS:
            omitted["models"].append({"node": model, "reason": "no exported parameter"})

    def omit(model, reason):
        # A model left out takes its exportable parameters with it; they are listed too.
        omitted["models"].append({"node": model, "reason": reason})
        paths = sorted({path for s in sets.get(model, {}).values() for path, _ in s["params"].values()})
        omitted["parameters"] += [{"node": path, "reason": f"its model is omitted: {reason}"} for path in paths]

    out = []
    for model in sorted(set(sets) | set(CURATED_SETS)):
        node = graph.get(model)
        if node is None:
            omit(model, "not in the input tree")
            continue
        fidelity = FIDELITY.get(node["props"].get("model_family"))
        if fidelity is None:
            omit(model, f"model_family {node['props'].get('model_family')!r} has no fidelity")
            continue
        form, reason = formulation(model, node)
        if form is None:
            omit(model, reason)
            continue
        parameter_sets = [
            {"id": key, "label": s["label"], "parameters": [e for _, e in s["params"].values()]}
            for key, s in sets.get(model, {}).items()
        ] + CURATED_SETS.get(model, [])
        out.append({"node": model, "label": node["label"], "fidelity": fidelity, "formulation": form,
                    "parameter_sets": parameter_sets})
    return out


# ── assembling and checking ───────────────────────────────────────────────────


def check(pack, graph):
    problems = []
    for location, source, tier in cited(pack):
        problem = span_problem(source, tier)
        if problem:
            problems.append(f"{location} ({source['node']}): {problem}")
    named = {m["node"] for m in pack["models"]}
    for e in pack["effects"]:
        named |= {e["cause"], e["mechanism"], e["measure"], e["source"]["node"]}
    for f in pack["fixtures"]:
        named |= {f["finding"], f["model"]}
    for e in pack["effects"]:
        estimates = ESTIMATES.get(e["id"], [])
        if ("magnitude" in e) != bool(estimates):
            problems.append(f"effect {e['id']}: a magnitude must name the effect estimates it restates")
        for n in estimates:
            props = graph.get(n, {}).get("props", {})
            if props.get("magnitude") != e.get("magnitude", {}).get("value"):
                problems.append(f"effect {e['id']}: magnitude is not {n}'s {props.get('magnitude')}")
            if props.get("standing") != e["tier"]:
                problems.append(f"effect {e['id']}: tier is not {n}'s standing {props.get('standing')}")
    problems += [f"{n}: not a node in the input tree" for n in sorted(named) if n not in graph]
    sets = {m["node"]: {s["id"] for s in m["parameter_sets"]} for m in pack["models"]}
    scenarios = {s["id"] for s in pack["scenarios"]}
    for f in pack["fixtures"]:
        if f["model"] not in sets:
            problems.append(f"fixture {f['id']}: model {f['model']} is not in the pack")
        for s in f["parameter_sets"]:
            if s not in sets.get(f["model"], set()):
                problems.append(f"fixture {f['id']}: {f['model']} has no parameter set {s}")
        if f["scenario"] not in scenarios:
            problems.append(f"fixture {f['id']}: scenario {f['scenario']} is not in the pack")
    ids = [f["id"] for f in pack["fixtures"]]
    problems += [f"fixture id {i} appears twice" for i in sorted(set(ids)) if ids.count(i) > 1]
    for m in pack["models"]:
        for s in m["parameter_sets"]:
            if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", s["id"]):
                problems.append(f"{m['node']}: set id {s['id']!r} does not fit the schema's pattern")
            names = [p["name"] for p in s["parameters"]]
            problems += [f"{m['node']}#{s['id']}: {n} appears twice" for n in sorted(set(names)) if names.count(n) > 1]
            for p in s["parameters"]:
                r = p.get("valid_range")
                if r and "value" in p and not r["min"] <= p["value"] <= r["max"]:
                    problems.append(f"{m['node']}#{s['id']}/{p['name']}: value outside its valid range")
        ids = [s["id"] for s in m["parameter_sets"]]
        problems += [f"{m['node']}: set {i} appears twice" for i in sorted(set(ids)) if ids.count(i) > 1]
    return problems


def yaml_str(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def main():
    graph = read_graph()
    commit = os.environ.get("YIDAM_INPUT_COMMIT", "")
    if not re.fullmatch(r"[0-9a-f]{40}", commit):
        raise SystemExit("engine-pack: $YIDAM_INPUT_COMMIT is not a commit; run this step with `yidam run`")
    omitted = {"parameters": [], "models": []}
    pack = {
        "pack_format": 1,
        "corpus": "land-use-activity",
        "corpus_commit": commit,
        "produced_by": {
            "kind": "capability",
            "name": "land-use-activity/.yidam/capabilities/engine-pack.py",
            "note": (
                "Models and parameter sets are generated from the parameter class; scenarios, fixtures "
                "and effects are curated in the capability. Every span is checked "
                "against the corpus at corpus_commit before the pack is written. Omissions are listed in "
                ".yidam/computed/engine-pack-omissions.yml."
            ),
        },
        "models": models(graph, omitted),
        "effects": EFFECTS,
        "scenarios": SCENARIOS,
        "fixtures": FIXTURES,
    }
    problems = check(pack, graph)
    if problems:
        raise SystemExit("engine-pack: refusing to write a pack whose sources do not hold:\n  " + "\n  ".join(problems))

    out = os.path.join(os.environ["YIDAM_OUT"], ".yidam", "computed")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "engine-pack.json"), "w", encoding="utf-8") as fh:
        json.dump(pack, fh, ensure_ascii=False, indent=2)
        fh.write("\n")

    n_params = sum(len(s["parameters"]) for m in pack["models"] for s in m["parameter_sets"])
    lines = [
        "# What engine-pack left out of .yidam/computed/engine-pack.json, and why. Written by",
        "# .yidam/capabilities/engine-pack.py; see .yidam/decisions/engine-pack.yml.",
        "# The commit it was computed from is in .yidam/runs/engine-pack.yml, not here.",
        "exported:",
        f"  models: {len(pack['models'])}",
        f"  parameter_sets: {sum(len(m['parameter_sets']) for m in pack['models'])}",
        f"  parameters: {n_params}",
        f"  scenarios: {len(pack['scenarios'])}",
        f"  fixtures: {len(pack['fixtures'])}",
        f"  effects: {len(pack['effects'])}",
        "omitted:",
        f"  models: {len(omitted['models'])}",
        f"  parameters: {len(omitted['parameters'])}",
        "models:",
    ]
    lines += [f"  - model: {m['node']}\n    sets: [{', '.join(s['id'] for s in m['parameter_sets'])}]"
              for m in pack["models"]]
    for kind in ("models", "parameters"):
        omitted[kind].sort(key=lambda o: o["node"])
        lines.append(f"omitted_{kind}:" + ("" if omitted[kind] else " []"))
        lines += [f"  - node: {o['node']}\n    reason: {yaml_str(o['reason'])}" for o in omitted[kind]]
    with open(os.path.join(out, "engine-pack-omissions.yml"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
