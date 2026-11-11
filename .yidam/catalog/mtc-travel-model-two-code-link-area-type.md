---
name: MTC Travel Model Two — codeLinkAreaType.py (area-type preprocessing script)
description: "The script with which the Metropolitan Transportation Commission's Travel Model Two classifies the Bay Area into six area types. For each micro-zone it sums population and employment over all micro-zones whose centroids lie within a box half a mile either side, computes (population + 2.5 × employment) / acres, and classes the result: under 6 rural, under 30 suburban, under 55 urban, under 100 urban business, under 300 CBD, and 300 or more regional core. Each link takes the lower-numbered (denser) area type of its two end nodes' nearest micro-zones. The whole 129-line file read."
type: other
obtained: true
retrieved: 2026-11-11
ttl_days: 365
location:
  - kind: url
    value: https://github.com/BayAreaMetro/travel-model-two-frompb/blob/f7c00066ea/model-files/scripts/preprocess/codeLinkAreaType.py
    description: the script at commit f7c00066ea in MTC's repository of the Travel Model Two code delivered by its consultant
---

# MTC Travel Model Two — codeLinkAreaType.py

## What it is

A Python preprocessing script in the Metropolitan Transportation Commission's Travel Model Two,
the San Francisco Bay Area's activity-based model, in the repository of the code as delivered
by its consultant (`BayAreaMetro/travel-model-two-frompb`). It is code, not a report: it states
the rule by running it. The file was last changed in commit f7c00066ea of 2016-07-07, which
moved the scripts to `model-files`.

## What was read

The whole file, 129 lines, retrieved 2026-11-11 (sha256 ab5e983e…6d2e98). Not read: the model's
other scripts, and the documentation of how area type enters its other components. The README
of MTC's Travel Model One zonal data (`utilities/taz-data-baseyears/README.md`) was read for its
AREATYPE codes only and is not catalogued.

## What it establishes

- **The density measure.** For each micro-zone, the populations and employment of all
  micro-zones whose centroids fall within a square of half a mile either side of it
  (`BUFF_DIST = 5280 * 0.5` feet) are summed, and density = (1 × total population + 2.5 ×
  total employment) / total acres. [verified]
- **The classes.** Under 6 rural (5); under 30 suburban (4); under 55 urban (3); under 100
  urban business (2); under 300 CBD (1); otherwise regional core (0). [verified] Travel Model
  One's zonal data use the same six codes, "0=regional core, 1=central business district,
  2=urban business, 3=urban, 4=suburban, 5=rural", carried forward from its 2015 zone data.
  [verified]
- **Links.** Each network link takes the minimum code, the denser class, of the micro-zones
  nearest its two end nodes. [verified]

## What it does not establish

- **Why these thresholds, or the weight 2.5 on jobs.** The script states them without source.
- **That this is how the 1990 survey file's CBD dummies were made.** Those dummies predate the
  script by decades.
- **Acres of what.** The script divides by the micro-zones' total acres; whether that is land
  area or includes water is set by its input file, not read.

## Access constraints

Public on GitHub. No licence file was read.

## Currency

Code as of 2016. Travel Model Two has since moved to other repositories, where this file was
not found.
