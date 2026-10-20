---
name: "Wei 2019 — Investigating the influence of weather on public transit passengers' travel behaviour"
description: "PhD thesis, University of Queensland, School of Earth and Environmental Science, 2019 (doi 10.14264/uql.2020.45), open in UQ eSpace; the full PDF was read. Twelve months of Brisbane go card records, July 2015 to June 2016, matched to half-hourly weather from six stations interpolated to the suburb of each journey's start. Chapter 6 regresses, by OLS, each frequent rider's boarding time, as a z-score against that rider's own journeys, on rain, wind and heat index in the half hour, separately by passenger type and time period. For 22,360 frequent adult riders the rain coefficient is +0.097 in the morning peak (later boarding), +0.156 off-peak, −0.152 in the evening peak (earlier) and −0.072 at night, all significant at 0.001; seniors, children and students show the same pattern. The thesis reads this as passengers postponing trips in poor weather in the morning and off-peak and leaving earlier in the evening peak. Sizes are in standard deviations of a rider's own boarding time with no minutes, sample sizes, standard errors or fit given, and the unit of rain is stated two ways. Contents, front matter, chapters 3 and 6 and sections 7.1.4, 7.2.3 and 7.3 read."
type: report
obtained: true
retrieved: 2026-10-20
ttl_days: 365
location:
  - kind: identifier
    value: doi:10.14264/uql.2020.45
    description: Wei 2019, University of Queensland thesis
  - kind: url
    value: https://espace.library.uq.edu.au/view/UQ:f886e7d
    description: UQ eSpace record, marked open access
  - kind: url
    value: https://espace.library.uq.edu.au/view/UQ:f886e7d/s4372003_final_thesis.pdf
    description: Final thesis PDF in UQ eSpace (read)
---

# Wei 2019

## What it is

Ming Wei, "Investigating the influence of weather on public transit passengers' travel
behaviour", PhD thesis, The University of Queensland, School of Earth and Environmental
Science, 2019. Jonathan Corcoran, an author of
[Tao et al. 2018](tao-corcoran-rowe-hickman-2018-weather-bus-ridership.md) and
[Kim & Corcoran 2025](kim-corcoran-2025-departure-time-peakedness-seq.md), is a co-author of
the one published paper included in it. A doctoral thesis, examined but not as a whole peer
reviewed.

It has three analyses of the same data: weather and daily and half-hourly ridership for the
whole system (chapter 4), the same by suburb with geographically weighted regression (chapter
5), and weather and individual riders' travel features (chapter 6).

## What was read

The eSpace PDF, 174 pages, 7,188,167 bytes, md5 matching the record's checksum, sha256
d6bffe9d…9b02. The file was saved from a browser by the user, because eSpace answers scripted
requests with a bot challenge. Read from extracted text: the contents, the front matter
(declaration and publications), chapter 3 (study context, data and methods), chapter 6
(individual level), and sections 7.1.4, 7.2.3 and 7.3 of the conclusion. Not read: the
abstract as evidence, chapters 1, 2, 4 and 5, the rest of chapter 7, and the references. The
extracted tables sometimes put significance stars on a line of their own, so for a few cells
which coefficient a star belongs to is read from the layout.

## What it establishes

- **Data** (sections 3.2.1–3.2.2). TransLink go card records for Brisbane, July 2015 to June
  2016: 146,872,167 transactions, each with card, journey and trip IDs, route, boarding and
  alighting stops and times, and card type (adult, senior, child, secondary student, tertiary
  student). Weather from six stations in and around Brisbane at half-hour intervals: rain (mm),
  temperature, wind speed and relative humidity, combined into a heat index.
- **Individual measures** (section 3.3.3). Trips are joined into journeys. Each journey gets
  the half-hourly weather of its start stop's suburb, interpolated from the stations by inverse
  distance. Start time, end time and the distances of the start and end stops from City Hall
  are scaled to [0, 1]. A journey's z-score for each feature is its distance from that rider's
  own mean in that rider's standard deviations. Each z-score is regressed by OLS on rain, wind
  and heat index, with and without their interactions; no other covariates are listed.
- **Who is modelled** (sections 6.1–6.2). Adults with more than 201 journeys in the year, the
  top 10%: 22,360 riders, to exclude visitors. All seniors, children and students, on weekdays
  or school days only. Periods for adults: morning peak 6:30–8:30, off-peak 8:30–16:00, evening
  peak 16:00–18:30, night 18:30–22:30 (Table 3.2).
- **Boarding time** (Tables 6.1–6.14). Rain coefficients on boarding-time z-score, with
  interactions in the model:

  | Riders, period | Rain | Rain × heat index |
  |---|---|---|
  | Adult, morning peak | +0.097*** | −0.503*** |
  | Adult, off-peak | +0.156*** | +0.234** |
  | Adult, evening peak | −0.152*** | −0.065 |
  | Adult, night | −0.072*** | −0.093 |
  | Senior, 8:00–15:00 | +0.184*** | +0.363*** |
  | Secondary student, morning peak | +0.095*** | +0.772*** |
  | Secondary student, afternoon peak | −0.095*** | +0.209 |
  | Tertiary student, morning peak | +0.077*** | +0.199*** |
  | Tertiary student, afternoon peak | −0.186*** | −0.075*** |

  *** significant at 0.001, ** at 0.01. Alighting-time coefficients follow the boarding-time
  ones and are smaller. The thesis concludes that across passenger types riders "tend to
  postpone their trip in poor weather condition" in the morning peak and off-peak, and in the
  evening peak "are prone to start their trip at an earlier time" (sections 6.3, 7.1.4), and
  recommends more service for earlier evening departures on rainy days (section 7.2.3).
- **Adults in the morning** (section 6.1). Rain alone goes with later boarding, more so with
  strong wind; with rain and a high heat index together the interaction is negative and larger,
  which the thesis reads as bringing the morning journey forward. The alighting stop is not
  affected in the morning peak.

## What it does not establish

- **How many minutes rain moves boarding.** Coefficients are in each rider's own standard
  deviations of boarding time; the thesis gives neither those standard deviations nor any
  conversion to minutes.
- **That the shift is the rider's choice.** Boarding time is when the card is tapped on the
  bus. A bus running late in rain makes the tap later without any change in when the rider
  left home. That is an inference.
- **What the rain unit is.** Chapter 3 calls the individual-level rain variable the rainfall
  rate in mm/h and also refers it to the rain classes of Table 3.5 (0 no rain to 4 violent),
  so a coefficient is per mm/h or per class step.
- **Precision and fit.** No sample sizes of journeys, standard errors, R² or the chosen form of
  each model are reported; only stars.
- **Shifts across period boundaries.** Each period is modelled from its own journeys, so a
  morning journey that rain moves past 8:30 leaves the morning sample. Whether the z-scores are
  computed within each period or over all a rider's journeys is not stated. That is an
  inference from the method as written.
- **Riders who stop using transit in rain**, or change mode to it; only journeys made enter.

## What else it holds, unread

Chapter 2 reviews the weather and travel literature and sets out a conceptual model. Chapter 4
models daily and half-hourly ridership by mode and passenger type and searches for weather
thresholds with a genetic algorithm. Chapter 5 maps the weather–ridership relationship by
suburb. None were read for this entry.

## Defects

- **The individual analysis is called chapter 5 where it is chapter 6.** Section 6.3 opens
  "Chapter 5 has presented an investigation" of individual riders, and section 7.1.4 says the
  same.
- **The rain unit is stated two ways** at the individual level: mm/h, and the levels of Table
  3.5.

## Access constraints

Open access in UQ eSpace; the declaration makes the thesis available for research and study
under the Copyright Act 1968. The PDF is behind a bot challenge for scripted requests. The
included paper, Wei et al. 2019 in Transportation Research Part A (doi
10.1016/j.tra.2019.05.003), is on adult ridership in the system-level analysis; it was not
retrieved. Whether a later journal paper reports chapter 6 was not checked.

## Currency

Go card data July 2015 to June 2016. Thesis of 2019.
