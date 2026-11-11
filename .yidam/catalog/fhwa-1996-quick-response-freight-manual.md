---
name: "FHWA (1996) — Quick Response Freight Manual, Final Report (Cambridge Systematics, COMSIS and University of Wisconsin–Milwaukee)"
description: "FHWA's quick-response procedure for commercial vehicle trip tables. Its Table 4.1 gives default commercial vehicle trip destinations per employee and per household per day, by four-tire vehicles, single unit trucks of six or more tires and combinations, taken from a 1992 Phoenix truck model. Read here for Table 4.1, its notes and the vehicle classes, pp. 4-1 to 4-9."
type: report
obtained: true
retrieved: 2026-11-10
location:
  - kind: url
    value: https://rosap.ntl.bts.gov/view/dot/37257/dot_37257_DS1.pdf
    description: the report PDF on USDOT's ROSA P repository, fetched and hashed on 2026-11-10
artifacts:
  - sha256: 2e53bb2420bbe6136442a469d0dbb422fc3a7f95cba823b6fa930a2441967e39
    bytes: 1468738
    media_type: application/pdf
    retrieved: 2026-11-10
    from: 0
    vault: none
    redistributable: true
---

Cambridge Systematics, Inc., COMSIS Corporation and University of Wisconsin–Milwaukee,
*Quick Response Freight Manual*, Final Report, prepared for the Federal Highway
Administration, Office of Planning and Environment, September 1996 (contracts
DTFH61-93-C-00075 and DTFH61-93-C-00216). A US government work.

**How it was read.** The PDF has a text layer. Text was extracted with `pdftotext -layout`
and Chapter 4's pages 4-1 to 4-9 read. Page numbers are the report's own.

**What it holds.**

- **The three classes** (p. 4-1). The procedure "produces trip tables that can be assigned to
  highway networks for three classes of commercial vehicles: Four-tire commercial vehicles,
  including delivery and service vehicles, Single unit trucks with six or more tires,
  Combination trucks consisting of a power unit (truck or tractor) and one or more trailing
  units."
- **Table 4.1, "Trip Generation Rates"** (p. 4-4), in "Commercial Vehicle Trip Destinations
  (or Origins) per Unit per Day", columns Four-Tire Vehicles, Single Unit Trucks (6+ Tires),
  Combinations and TOTAL:
  - Agriculture, Mining and Construction (per employee): 1.110, 0.289, 0.174, 1.573
  - Manufacturing, Transportation, Communications, Utilities and Wholesale Trade: 0.938,
    0.242, 0.104, 1.284
  - Retail Trade: 0.888, 0.253, 0.065, 1.206
  - Office and Services: 0.437, 0.068, 0.009, 0.514
  - Households: 0.251, 0.099, 0.038, 0.388
- **What the rates are** (p. 4-3). "The trip generation rates shown in Table 4.1 are for trip
  destinations (which, on an average day, are equal to trip origins). These rates were taken
  from a Phoenix, Arizona study", Earl Ruiter, Cambridge Systematics, *Development of an
  Urban Truck Travel Model for the Phoenix Metropolitan Area*, February 1992, FHWA-AZ92-314.
  The Phoenix results were chosen "because they provide an internally-consistent set of trip
  generation rates and trip times, compared with potentially inaccurate rates derived from
  mixing results from a large number of studies in which the exact trip generations, vehicle
  definitions and employment categories used are mostly unclear or unknown" (pp. 4-3 to 4-4).
- **Footnote 2** (p. 4-4). "The trip generation rates in Table 4.1 were increased to account
  for under-reporting and the fact that the survey did not cover trips with one end outside
  the region. The rates for combinations were increased disproportionately because
  combinations tend to be used for intercity shipments to a much greater degree than the
  other two classes of commercial vehicles." The factors are not given.
- **Use** (p. 4-3). The rates are applied to the number of households and employees "located
  in the traffic analysis zone". They are zone rates for a regional trip table, not counts at
  a site.
- **Alternatives** (p. 4-9). "In many situations one would want to use site-specific trip
  generation rates particularly if the site characteristics are very much different from the
  Phoenix area"; Appendix D holds per-employee rates from other studies. Appendix D was not
  read.

**Not read.** The Phoenix report itself, so how the survey sampled vehicles, which year's
diaries it used and how a trip was attributed to households rather than employment are not
known here. The 2007 *Quick Response Freight Manual II* reprints a Phoenix table; it was not
read.
