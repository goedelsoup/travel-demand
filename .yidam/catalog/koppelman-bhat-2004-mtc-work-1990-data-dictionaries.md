---
name: Koppelman and Bhat course team — data dictionaries for the MTC 1990 Bay Area home-based work file (2004, and the earlier KPMGWORK documentation)
description: "Two documentation files that travel with the 5,029-trip San Francisco Bay Area home-to-work file on which Koppelman and Bhat's course estimates its work mode choice models, in the course's raw-data folder as TFResource distributes it. Both state the zone density variables' units: employment density is employment per commercial/industrial acre and population density population per residential acre, in the residence zone and the work zone alike. So the density Model 26W's coefficients multiply is per acre, and per net acre of the land use, not per acre of the zone. Both name costs in cents and income in thousands of dollars without a price year. The 2004 dictionary describes the same master file, 5,029 trips in 22,033 rows, with the course's variable names; the earlier one, for KPMGWORK.SYS/ASC with 60 variables, is the file author's."
type: document
obtained: true
retrieved: 2026-11-27
ttl_days: 3650
location:
  - kind: url
    value: https://github.com/tfresource/modechoice/blob/23cfd46fbb4b151823165900b0e945c54e66215d/data-raw/Work%20Trips/SF%20MTC%20Work%20MC%20Data%20Dictionary.doc
    description: "the 2004 dictionary, \"Last update: June 3, 2004 by Laurie G.\", 33,280 bytes, sha256 d34cc208…dc7d5de (downloaded and read in full)"
  - kind: url
    value: https://github.com/tfresource/modechoice/blob/23cfd46fbb4b151823165900b0e945c54e66215d/data-raw/Work%20Trips/Original%20Documentation%20for%20Bay%20area%20home.doc
    description: "the earlier documentation of KPMGWORK.SYS/ASC, 43,520 bytes, sha256 d4efaacc…8dbd (downloaded and read in full)"
---

# Data dictionaries for the MTC 1990 Bay Area home-based work file

## What it is

Two Word files in `data-raw/Work Trips/` of TFResource's repository of the Koppelman and Bhat
course ([Koppelman and Bhat 2006](koppelman-bhat-2006-self-instructing-course-mode-choice.md)),
`tfresource/modechoice`, read at commit 23cfd46 (22 May 2023). The repository holds the
course's bookdown edition, its original PDF and the raw data folder the course team used.

- *SF MTC Work MC Data Dictionary* — "Last update: June 3, 2004 by Laurie G." It lays out the
  "SF MTC Work MC Data" master file, "5,029 trips; 22,033 rows", in idcase/idalt format, and
  lists its fields under the names the course's LIMDEP commands use (Figure A.3).
- *Original Documentation for Bay area home* — the file as KPMGWORK.SYS and KPMGWORK.ASC, "a
  total of 5029 home-based trips and 60 variables", written by whoever extracted it ("I selected
  only the AM home-to-work trip for each individual"), with that author's preliminary MNL results.

## What was read

Both files whole, converted to text. Not read: the repository's other raw-data files except
the two short variable definitions of the combined household and shopping files, which define
a different, composite density.

## What it establishes

- **The density variables' units** [verified]. The 2004 dictionary: "WkEmpDen Work Zone
  Employment Density (Employment per Commercial/Industrial Acreage)" and "WkPopDen Work Zone
  Population Density (Population per Residential Acreage)", and RsEmpDen and RsPopDen likewise
  for the residence zone. The earlier documentation says the same of `wempden`, `wpopden`,
  `hempden` and `hpopden`.
- **It is the course's file** [verified]. Same trip count and row count as the file Larch
  distributes ([MTC 1990 data](larch-mtc-work-1990-mode-choice-data.md)), the same six modes and
  availability rules (bike under 12 network miles, walk under 4), and the same variable names.
- **Money** [verified]. Costs are "Travel cost (cents)" and income "Household Income (in
  thousand's of dollars)"; neither file names a price year.
- **The CBD dummies** [verified]. `WkCCBD` is working "in core business district of SF";
  `WkNCCBD` working "in non_core SF CBD or San Jose CBD or Oakland CBD". Named districts, not a
  density class.

## What it does not establish

- **That the per-acre reading is MTC's own.** These are the course team's and the file author's
  documentation, not MTC's zonal database specification; the two agree. [inference]
- **The acreage itself.** The densities are over each zone's land in that use, net; the files
  give no zone areas, so gross densities cannot be recovered from them.
- **Why the course prints "employees per square mile".** Nothing read explains the label.

## Access constraints

Public on GitHub. No licence was read for the data folder.

## Currency

Documentation of a 1990 survey file, last updated 2004. Stable.
