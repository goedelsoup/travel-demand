---
name: "Noland 2025 — Measuring induced travel elasticities associated with local roads from trip generation (Findings)"
description: "A short open-access article in Findings (June 2025, doi 10.32866/001c.140725), read in full. It says no published study estimates induced travel on local roads, and that Noland (2001) covers several functional classes but not local roads. It does not estimate one either. It sets out a hypothetical exurban development of 80 houses on 4.32 new lane-km of local road, counts the VKT its households drive to leave it at 2, 5 or 10 round trips per household per day, and divides that VKT's share of each county's local-road VKT by the new lane-km's share of the county's local lane-km. On New Jersey and Maryland county data the resulting 'implied elasticity' averages 0.097 (standard deviation 0.073) at 2 trips a day and 0.484 (0.365) at 10, from 0.025 in dense New Jersey counties to 1.383 in rural Kent County, Maryland. Every value depends on assumptions the article states: that all residents are new to the region, that no one walks out, and that only travel inside the development counts. The article reads it as generally below the elasticities for higher road classes, which it puts at 1.0 or slightly higher."
type: paper
obtained: true
retrieved: 2026-10-21
ttl_days: 365
location:
  - kind: identifier
    value: doi:10.32866/001c.140725
    description: Findings, June 2025; open access, CC BY-SA 4.0
  - kind: url
    value: https://findingspress.org/article/140725.pdf
    description: Published PDF, 10 pages (read in full)
  - kind: url
    value: https://findingspress.org/article/140725-measuring-induced-travel-elasticities-associated-with-local-roads-from-trip-generation/attachment/288303.pdf
    description: Supplemental material, urban and rural local roads separately (not retrieved)
---

# Noland 2025

## What it is

Robert B. Noland (Bloustein School of Planning and Public Policy, Rutgers University),
"Measuring Induced Travel Elasticities associated with Local Roads from Trip Generation",
*Findings*, June 2025, doi 10.32866/001c.140725. Submitted 26 July 2024, accepted 10 June
2025, published 14 June 2025. *Findings* is a peer-reviewed journal of short articles. Its
author also wrote Noland (2001), the state-level study that
[Handy & Boarnet 2014](handy-boarnet-2014-highway-capacity-induced-travel.md) restates.

## What was read

The published PDF: 10 pages, 353,451 bytes, sha256
7cae4aff823fd4af162df7670a9fa7c21b8d1406d18ae95a362c832d2071e968. Read in full from the
extracted text, with Tables 1–6 and the references. The equation on page 5 did not extract.
Its form is given below from the variables the text defines, and checked against the tables.

## What it establishes

- **The gap** (page 1; page 5). "To the best of my knowledge, no research on induced travel
  associated with local roads has been published." Studies estimate elasticities "for higher
  functional road classes, usually for interstates, motorways, and principal arterials".
  "Noland (2001) has estimates for multiple functional classifications, but not local roads."
  Estimates are own-elasticities by road type, "with no cross-elasticities between different
  road types".
- **The method is a calculation, not an estimate** (pages 2–4).
  - **The development.** About 17.5 ha, 80 lots of about 0.22 ha. Six streets 120 m apart on
    a grid: 2.16 km of centre line, 4.32 lane-km.
  - **The travel.** One trip out from every house is 39.6 km in all (Table 1). Each trip is
    counted with its return, so 2 trips a day per house is 158.4 km a day, or 57,816 km a
    year (Table 2).
  - **The trip rates.** 2, 5 and 10 a day, chosen against the 2017 NHTS: 5.1 vehicle trips
    per household per day, or 8.43 person trips at 2.5 persons. Also against a Virginia
    count of 9.2–10.8.
- **The implied elasticity** (page 5). The new VKT as a share of the county's local-road VKT,
  divided by the new lane-km as a share of its local-road lane-km. That is, (VKTnew/VKT) ÷
  (NewLKm/LKm). Applying this form to the printed figures reproduces Table 3 and Table 4 rows
  for six counties to the third decimal. [inference, from the arithmetic]
- **Data** (page 2; Tables 3–4). County local-road VKT and lane-miles from the New Jersey
  (21 counties) and Maryland (24 jurisdictions) transport departments. Daily VMT is
  annualised and all units converted to metric. New Jersey reports only centre-line miles,
  which the article doubles. The article notes that state data on local roads "may be of
  lower quality", especially VMT.
- **Results** (Tables 3–6, pages 6–8).
  - **New Jersey counties:** 0.025 to 0.058 at 2 trips a day, 0.124 to 0.289 at 10.
  - **Maryland:** 0.068 to 0.277 at 2 trips a day, 0.339 to 1.383 at 10.
  - **Both states' counties pooled** (Table 5):
    - all local roads average 0.097 (s.d. 0.073) at 2 trips a day, 0.242 (0.183) at 5 and
      0.484 (0.365) at 10;
    - urban local roads 0.095 to 0.473;
    - rural local roads 0.122 to 0.611.
  - **Statewide** (Table 6): New Jersey 0.031 to 0.154, Maryland 0.115 to 0.575, both states
    0.056 to 0.279.
  - The Table 5 average and standard deviation for all local roads at 2 trips a day reproduce
    from the 45 printed county values. [inference, from the arithmetic]
- **What the size depends on** (pages 5–6). Variation follows "initial VKT levels and the
  extent of the local road network". Values are high where a county's local roads carry
  little traffic, and low over a whole state.
- **Assumptions the author states** (pages 4–6).
  - **Every household is new to the region.** This is supported by Duranton & Turner (2012),
    who find an elasticity of population with respect to roads of 0.13, and Garcia-López et
    al. (2024), who find 0.723 in Great Britain. Both studies concern major roads.
  - **No one can walk out of the development.**
  - **Only driving inside the development counts.** Local-road travel at destinations is left
    out, which "would increase the value of the elasticities".
- **Comparison** (page 6). "Induced travel estimates in the most recent research have been
  found to be 1.0 or slightly higher"; "the calculations for local roads are smaller."

## What it does not establish

- **An observed response of travel to local-road capacity.** No VKT was measured on any road
  that was built. The numerator is an assumed trip rate times a drawn network. The result
  measures how small 4.32 lane-km and its traffic are against a county's totals.
  [inference]
- **Arterials or collectors.** The article is about local roads only. It gives no value for
  the classes between local roads and principal arterials, and its statement on Noland (2001)
  is all it says of that paper.
- **Induced travel in the usual sense.** The extra VKT is that of households assumed to be
  new to the region. That assumption is the induced share. A household moving from elsewhere
  in the region would add less. [inference]
- **Urban and rural values by county.** These are in the supplement, which was not
  retrieved; only Table 5's summaries were read.

## What else it holds, unread

The supplemental material (urban and rural local roads separately by county). None of the
works cited was read through this article.

## Defects

- **Table 3's caption says 2023 data; its note says 2022.**
- **The licence is named two ways.** "Creative Commons Attribution 4.0 International License
  (CCBY-SA-4.0)", with links to CC BY-SA 4.0.
- **"Trips" may be counted twice.** NHTS vehicle trips are one-way. The article counts each
  "trip" with its return, so its 5 trips a day is ten traversals, about twice the NHTS 5.1
  one-way trips. The NHTS definition is from outside this source and was not checked here.
  [inference]
- **A garbled sentence on page 4.** "newcomers would have moved to where they previously
  resided"; the sense seems to be that others move into the homes the newcomers left.
  [inference]
- **The equation is an image** that did not extract; its form is reconstructed above.

## Access constraints

Open access under CC BY-SA 4.0, with no registration.

## Currency

Published June 2025, on 2017 NHTS trip rates and 2022–2023 state road data.
