---
name: "U.S. Census Bureau — American Community Survey 1-year estimates, 2015 and 2017, Table B25124, Tenure by Household Size by Units in Structure, for the District of Columbia and San Francisco County"
description: "ACS 1-year summary file sequences holding Table B25124 for the District of Columbia and California, 2015 and 2017, with each year's geography file and sequence-table lookup. Renter-occupied households by household size, 1 to 5 or more persons, in buildings of 5–19, 20–49 and 50 or more units, with margins of error. Downloaded and hashed from www2.census.gov."
type: dataset
obtained: true
retrieved: 2026-10-20
location:
  - kind: url
    value: https://www2.census.gov/programs-surveys/acs/summary_file/2015/data/1_year_seq_by_state/DistrictofColumbia/20151dc0146000.zip
    description: 2015 District of Columbia, sequence 0146, which holds B25124, downloaded
  - kind: url
    value: https://www2.census.gov/programs-surveys/acs/summary_file/2015/data/1_year_seq_by_state/California/20151ca0146000.zip
    description: 2015 California, sequence 0146, downloaded
  - kind: url
    value: https://www2.census.gov/programs-surveys/acs/summary_file/2017/data/1_year_seq_by_state/DistrictofColumbia/20171dc0147000.zip
    description: 2017 District of Columbia, sequence 0147, which holds B25124, downloaded
  - kind: url
    value: https://www2.census.gov/programs-surveys/acs/summary_file/2017/data/1_year_seq_by_state/California/20171ca0147000.zip
    description: 2017 California, sequence 0147, downloaded
  - kind: url
    value: https://www2.census.gov/programs-surveys/acs/summary_file/2015/data/1_year_seq_by_state/DistrictofColumbia/g20151dc.csv
    description: 2015 District of Columbia geography file, downloaded
  - kind: url
    value: https://www2.census.gov/programs-surveys/acs/summary_file/2015/data/1_year_seq_by_state/California/g20151ca.csv
    description: 2015 California geography file, downloaded
  - kind: url
    value: https://www2.census.gov/programs-surveys/acs/summary_file/2017/data/1_year_seq_by_state/DistrictofColumbia/g20171dc.csv
    description: 2017 District of Columbia geography file, downloaded
  - kind: url
    value: https://www2.census.gov/programs-surveys/acs/summary_file/2017/data/1_year_seq_by_state/California/g20171ca.csv
    description: 2017 California geography file, downloaded
  - kind: url
    value: https://www2.census.gov/programs-surveys/acs/summary_file/2015/documentation/user_tools/ACS_1yr_Seq_Table_Number_Lookup.txt
    description: 2015 1-year sequence and table lookup, downloaded
  - kind: url
    value: https://www2.census.gov/programs-surveys/acs/summary_file/2017/documentation/user_tools/ACS_1yr_Seq_Table_Number_Lookup.txt
    description: 2017 1-year sequence and table lookup, downloaded
artifacts:
  - sha256: 583424c6e7c42ed11a217b6e445d7e708756a2a23a6fff10d1c6dc5cadb46f63
    bytes: 3602
    media_type: application/zip
    retrieved: 2026-10-20
    from: 0
    vault: none
    redistributable: true
  - sha256: 09fb81fdecf103483589001fea04ccabf0c88cb74ea3abf300f4838cd9eb029c
    bytes: 236059
    media_type: application/zip
    retrieved: 2026-10-20
    from: 1
    vault: none
    redistributable: true
  - sha256: 5781756a15d9405514ffbbf454cf6d8993ecc9293fab37221f6e40289ff255f6
    bytes: 3147
    media_type: application/zip
    retrieved: 2026-10-20
    from: 2
    vault: none
    redistributable: true
  - sha256: 924b3589733e44d5c0924d13b0570f83d5f1f5a85ff87d79f3fa5159354d18a8
    bytes: 213278
    media_type: application/zip
    retrieved: 2026-10-20
    from: 3
    vault: none
    redistributable: true
  - sha256: 1e94002f9b078c947be92d0b97b407d7f6a1f34007f0c9c730616e83caaedab1
    bytes: 2192
    media_type: text/csv
    retrieved: 2026-10-20
    from: 4
    vault: none
    redistributable: true
  - sha256: c8aa640b857c1e03fdbd9b6e1f81dbd7a3930c4bfe31f89af8c279b655ba915e
    bytes: 117827
    media_type: text/csv
    retrieved: 2026-10-20
    from: 5
    vault: none
    redistributable: true
  - sha256: 1830151367bb35e3c45936e1680e0359669ba978c4489b007d6bff60aeaccd51
    bytes: 2192
    media_type: text/csv
    retrieved: 2026-10-20
    from: 6
    vault: none
    redistributable: true
  - sha256: 41286074fbeba1f19616c7d5a17f87e949607806e00cc78de07ed555bfc32849
    bytes: 119646
    media_type: text/csv
    retrieved: 2026-10-20
    from: 7
    vault: none
    redistributable: true
  - sha256: ec33e9fadf4febd36864e8e9439cf31339e8bece91b32bdae8cdb7da60282e34
    bytes: 1901019
    media_type: text/plain
    retrieved: 2026-10-20
    from: 8
    vault: none
    redistributable: true
  - sha256: d35a4facf6b39902b4df0008072b8719ef97a195279ad93619ed0b4bc98b7d5b
    bytes: 2005809
    media_type: text/plain
    retrieved: 2026-10-20
    from: 9
    vault: none
    redistributable: true
---

U.S. Census Bureau, American Community Survey, 1-year summary files, 2015 and 2017. Table
B25124, *Tenure by Household Size by Units in Structure*; universe, occupied housing units.
api.census.gov now redirects keyless requests to a missing-key page, so the sequence files
were taken from www2.census.gov instead and read with the lookup's start position, 140, for
B25124's first cell.

Read 2026-10-20. The District of Columbia is logical record 0000001, summary level 040,
04000US11. San Francisco County is logical record 0000037 in the California file, summary
level 050, 05000US06075, and is coextensive with the city. In each file the renter total is
the sum of the five renter household-size cells, and each size cell is the sum of its six
structure cells.
- **Table B25124, renter-occupied, by household size 1, 2, 3, 4 and 5 or more persons**:
  - District of Columbia, 2015, 20–49 units: 9,616, 4,229, 1,209, 949, 382; 50 or more:
    36,731, 18,315, 2,379, 2,035, 600.
  - District of Columbia, 2017, 20–49 units: 9,015, 3,820, 1,649, 993, 212; 50 or more:
    39,361, 19,232, 4,816, 1,439, 382.
  - San Francisco County, 2015, 20–49 units: 18,977, 8,675, 1,799, 488, 809; 50 or more:
    30,068, 13,377, 4,106, 1,509, 449.
  - San Francisco County, 2017, 20–49 units: 17,240, 8,615, 1,800, 610, 493; 50 or more:
    29,313, 15,551, 3,411, 2,042, 778.
  - Margins of error, 90%, are in the m-files; for one-person renter households in 50 or
    more units they are 2,875 (D.C. 2015), 2,696 (D.C. 2017), 2,870 (San Francisco 2015)
    and 2,965 (San Francisco 2017).
- **Not in the table**: the mean household size by units in structure. Table B25033 gives
  population by tenure by units in structure only to "5 or more" units.
