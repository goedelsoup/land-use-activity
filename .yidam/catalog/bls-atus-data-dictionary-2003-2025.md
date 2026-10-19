---
name: "BLS/Census — ATUS Data Dictionary, 2003–2025 Interview Data (June 2026)"
description: "The data dictionary for the public ATUS microdata files. Read for TEWHERE, the variable on the Activity file that records where each diary activity took place. PDF parsed directly."
type: document
obtained: true
retrieved: 2026-10-19
location:
  - kind: url
    value: https://www.bls.gov/tus/dictionaries/atusintcodebk0325.pdf
    description: dictionary PDF, text extracted
---

U.S. Bureau of Labor Statistics and U.S. Census Bureau, *American Time Use Survey (ATUS) Data
Dictionary: 2003-25 Interview Data, Variables collected in ATUS*, June 2026. BLS refused a
direct download, so the PDF was taken through a page fetch and its text extracted.

**TEWHERE**, p. 22, Activity File: "Edited: where were you during the activity?" Edited
universe: "All activities (except those noted below)". The valid entries are:
- places: 1 respondent's home or yard; 2 respondent's workplace; 3 someone else's home;
  4 restaurant or bar; 5 place of worship; 6 grocery store; 7 other store/mall; 8 school;
  9 outdoors away from home; 10 library; 11 other place; 30 bank; 31 gym/health club;
  32 post office; 89 unspecified place;
- modes, for travel: 12–21, from car, truck, or motorcycle (driver) to other mode of
  transportation; 99 unspecified mode of transportation.

"TEWHERE is not collected for activities with activity codes of 0101xx, 0102xx, 0104xx,
500105, or 500106." Codes 30–32 began in October 2004.

So the ATUS microdata state where each activity happened. The published tables catalogued
here, A-3 among them, do not break activity down by location; Table 6 of the annual release
does so for work alone.
