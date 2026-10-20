---
name: "Trafikanalys — Vehicle-kilometres of Swedish-registered road vehicles 1999–2015, with the 2016 quality declaration"
description: "Sweden's official vehicle-km statistics, estimated from odometer readings taken at vehicle inspection. Swedish-registered passenger cars drove 6.16 billion mil (61.6 billion km) in 2005, 6.21 billion in 2006 and 6.32 billion in 2007, rising 0.8% and then 1.8% a year. The figures count driving abroad. Where they are split by county or municipality, the kilometres go to the owner's home region, not to where they were driven, and Trafikanalys warns that they do not measure traffic in a region or residents' driving, since about a quarter of cars belong to companies and other legal persons. About a third of the 2016 values were imputed. The open statistics database gives passenger-car vehicle-km by county only from 2013, so the series cannot show Stockholm County across the 2006 charging trial. The 1999–2015 time series and the 2016 quality declaration were read in full."
type: dataset
obtained: true
retrieved: 2026-10-20
ttl_days: 365
location:
  - kind: url
    value: https://www.trafa.se/globalassets/statistik/vagtrafik/korstrackor/korstrackor-svenskregistrerade-fordon-1999-2015.pdf
    description: the 1999–2015 time series, 12 pages (read)
  - kind: url
    value: https://www.trafa.se/globalassets/statistik/vagtrafik/korstrackor/kvalitetsdeklaration-korstrackor-2016.pdf
    description: the quality declaration for the 2016 statistics, 16 pages (read)
  - kind: url
    value: https://api.trafa.se/api/structure?query=t10094&lang=sv
    description: the open statistics API's passenger-car vehicle-km product, t10094 (structure and coverage checked)
---

# Trafikanalys, Körsträckor 1999–2015

## What it is

*Körsträckor för svenskregistrerade vägfordon 1999–2015* ("Vehicle kilometres for Swedish road
vehicles") is a time series published by Trafikanalys, the Swedish transport analysis agency,
on 7 April 2016 and updated on 26 October 2016. It is a PDF of a spreadsheet: five tables, for
passenger cars, light lorries, heavy lorries, buses and motorcycles. Each gives the number of
vehicles in traffic, the total distance driven and the average distance, in *mil* (1 mil = 10 km).

*Körsträckor 2016 Kvalitetsdeklaration* is the agency's quality declaration for the same
statistic, published 12 April 2017. It describes the source register, the estimation model and
the known sources of error.

Both are official statistics built from administrative registers, not from traffic counts.

## What was read

- The time series: 12 pages, 393,395 bytes, sha256 07a39dccb622af58b554dc5bd3f01ef1a364dd118d849afdd9d09887d9b7c0bf.
  Read in full from extracted text: the introduction and Table 1 (passenger cars). Tables 2–5
  were seen but not used.
- The quality declaration: 16 pages, 458,651 bytes, sha256 e0b4dcb11a6fe5dc357934f0523438e4a6e4d6eb6ac537fa5dd973e801c081e7.
  Read from extracted text: purpose and users (1.1), contents and variables (1.2), reliability
  and model assumptions (2.1–2.2), comparability (5), access (section on availability to
  researchers) and history.
- The open statistics API at api.trafa.se, on 2026-10-20. The structure of product t10094
  (passenger cars, vehicle-km) lists years 2004–2025 and a dimension for county of
  registration. Queries returned data only for 2013 onwards; 2004–2012 came back empty. Its
  2013–2015 national totals match Table 1. The sister passenger-car products t10016, t10026 and
  t10036 hold vehicle counts, not vehicle-km.

## What it establishes

- **Method** (quality declaration 1.1, 1.2.2, 2.1). Annual distance is computed from pairs of
  odometer readings taken at inspection, with the days the vehicle was in traffic. Vehicles
  without a valid pair get an imputed distance, the average for vehicles of the same type; 34.7%
  were imputed in 2016. No uncertainty intervals are given because the imputation is not a
  statistical model.
- **What it measures** (time series introduction; quality declaration 1.1.1). How far
  Swedish-registered vehicles drove in a calendar year, "regardless of where these mil were
  driven", including abroad. It does not measure foreign vehicles in Sweden.
- **Regional figures** (time series introduction; quality declaration 1.2). A county split is
  produced because it is in demand. The agency says the figures "are not suitable" for
  municipal reporting because they "do not correspond to the traffic volume" there, and that
  conclusions about residents' driving cannot be drawn directly either, since about 25% of
  passenger cars are owned by legal persons.
- **Passenger cars, Sweden** (Table 1), in mil:

  | Year | Cars in traffic | Total distance | Average per car |
  |---|---|---|---|
  | 2004 | 4,689,599 | 6,125,068,678 | 1,306 |
  | 2005 | 4,744,718 | 6,158,036,407 | 1,298 |
  | 2006 | 4,813,525 | 6,207,406,936 | 1,290 |
  | 2007 | 4,867,107 | 6,319,684,828 | 1,298 |
  | 2008 | 4,833,533 | 6,367,674,932 | 1,317 |
  | 2009 | 4,827,462 | 6,272,007,118 | 1,299 |

  The agency notes that passenger-car totals peaked in 2008 and that the 2008–2009 recession
  broke the trend, mainly for private traffic.
- **Consistency over time** (history). A revised model introduced in 2012 was applied to all
  years back to 1999, so the agency reports no break in the series.
- **Access to the underlying data** (quality declaration, p. 11). The primary data are held by
  Trafikanalys for every year from 1999. Researchers can get de-identified microdata "after
  review", and SCB produces special tabulations of current and earlier registers to order.

## What it does not establish

- **Vehicle-km driven in Stockholm County.** The county figures follow the owner's address,
  include driving abroad, and attribute company cars to the company's county. By the agency's
  own account they are not traffic volumes for a region.
- **A county series across the 2006 trial or the 2007 reintroduction.** The open database
  starts its county split in 2013. Earlier county figures may exist in the yearly reports or the
  microdata; neither was read.
- **Any effect of the Stockholm charges.** Nothing in either document mentions them.

## What else it holds, unread

Tables 2–5 (lorries, buses, motorcycles); the quality declaration's remaining sections on
timeliness and dissemination; the yearly *Körsträckor* reports with their breakdowns by fuel,
owner, model year and county; the methods paper PM 2011:4.

## Defects

- **Typing errors.** The introduction has "2009‐20013" for 2009–2013 and "attunder" for "att
  under".
- **No uncertainty measure.** About a third of values are imputed, and no interval is given.

## Access constraints

None: both PDFs and the API are open. The microdata are available to researchers after
review, and special tabulations can be ordered from SCB; neither was tried.

## Currency

The time series covers 1999–2015 and the quality declaration 2016. Later editions exist
(1999–2024 series, 2025 quality declaration). Their national totals for 2013–2015 match this
series in the API, so the earlier years are not expected to have been revised. That is an
inference, not checked year by year.
