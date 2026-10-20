---
name: "Kim & Corcoran 2025 — Understanding everyday public transit travel habits: a measurement framework for the peakedness of departure time distributions"
description: "Travel Behaviour and Society 2025 (doi 10.1016/j.tbs.2025.101040); arXiv 2409.19524 v2, the accepted version, read. Twelve months of go card smart-card data, July 2015 to June 2016, for regular bus riders in Brisbane, Gold Coast and Sunshine Coast: 5,947,907 journeys by 29,640 cards, each origin–destination pair kept only with at least 50 journeys. Defines a rider's departure-time peakedness as the share of their journeys on that pair that start in their own busiest 20-minute window, and system peakedness as the share of all such journeys in the system's busiest 20 minutes. Figure 11 compares rain and no-rain days: on rain days riders' own peakedness is the same or slightly higher (Brisbane morning 0.67 against 0.64) and system peakedness the same (Brisbane morning 0.16 on both). The authors conclude that peakedness depends on passenger type more than on weather. How a rain day is defined is not stated, no test is reported, and the values are read from a bar chart. Peakedness does not measure whether departures move earlier or later. Sections 1–4 and the appendix headings read."
type: paper
obtained: true
retrieved: 2026-10-20
ttl_days: 365
location:
  - kind: identifier
    value: doi:10.1016/j.tbs.2025.101040
    description: Kim & Corcoran 2025, Travel Behaviour and Society
  - kind: identifier
    value: arXiv:2409.19524
    description: arXiv preprint, versions 1 (September 2024) and 2 (May 2025)
  - kind: url
    value: https://arxiv.org/pdf/2409.19524
    description: arXiv version 2 PDF, marked as accepted for publication in Travel Behaviour and Society (read)
---

# Kim & Corcoran 2025

## What it is

Jiwon Kim and Jonathan Corcoran, both of the University of Queensland, "Understanding everyday
public transit travel habits: a measurement framework for the peakedness of departure time
distributions", Travel Behaviour and Society, 2025. Corcoran is also an author of
[Tao et al. 2018](tao-corcoran-rowe-hickman-2018-weather-bus-ridership.md), which used smart-card
data from the same network.

The paper is a measurement paper about habit in departure times. Weather is one of three
"situational" comparisons in one figure, not the subject.

## What was read

arXiv version 2, 38 pages, 20,012,577 bytes, sha256 24cf093e…79ab, from extracted text, with
Figure 11 read from a rendered image of page 19. The PDF is marked "Accepted for publication in
Travel Behaviour and Society"; the published version was not compared. Read: sections 1–4
(introduction, method, results, conclusion) and the appendix headings. Not read: the appendices
(A–F) and the references. Tables 1 and 3 are images and were not read.

## What it establishes

- **Data** (section 3.1). Go card records of TransLink buses in Brisbane, Gold Coast and
  Sunshine Coast, July 2015 to June 2016; go card is about 87% of trips on the network. Journeys
  are grouped by card and origin–destination pair, and a pair is kept only with at least 50
  journeys in the year, about one a week or more. That leaves 5,947,907 journeys by 29,640
  cards; Brisbane has 50,336 pairs, Gold Coast 3,968 and Sunshine Coast 1,817. A departure is the
  boarding time at the origin stop, in 5-minute bins.
- **Measures** (section 2). A pair's peakedness ψ is the share of its departures in its own
  busiest h-minute window. System peakedness is the same share for all pairs' departures pooled
  with equal weight, and a coincidence factor, system peakedness divided by mean pair
  peakedness, shows how far riders' peak windows line up. A 20-minute window best separates
  riders (section 3.3). Pairs whose busiest 5 minutes fall before noon are morning, after noon
  evening.
- **Levels** (Table 2). With a 20-minute window, a regular rider's mean morning peakedness is
  0.61–0.63 across the three cities and evening 0.46–0.49: about three in five morning
  departures on a given pair fall in the same 20 minutes.
- **Rain** (section 3.4, Figure 11). Peakedness with a 20-minute window on rain and no-rain
  days, read from the bar labels:

  | | Mean rider ψ, rain | no rain | System ψ, rain | no rain |
  |---|---|---|---|---|
  | Brisbane, morning | 0.67 | 0.64 | 0.16 | 0.16 |
  | Brisbane, evening | 0.51 | 0.49 | 0.17 | 0.15 |
  | Gold Coast, morning | 0.62 | 0.60 | 0.13 | 0.13 |
  | Gold Coast, evening | 0.43 | 0.45 | 0.08 | 0.07 |
  | Sunshine Coast, morning | 0.66 | 0.63 | 0.13 | 0.13 |
  | Sunshine Coast, evening | 0.51 | 0.50 | 0.08 | 0.08 |

  The authors call peakedness "relatively stable" across weekday and weekend, school holiday and
  term, and rain and no rain, varying more by passenger type (children highest), and conclude
  that riders' habits show "less sensitivity to external conditions like weather".
- **Change over the year** (section 3.5). System peakedness shows no monotonic trend across
  three-month windows in any city, while about a quarter of long-term regular riders show a
  significant trend in their own, half rising and half falling.

## What it does not establish

- **Whether rain moves departures earlier or later.** Peakedness is concentration within a
  rider's own busiest window wherever that window falls; a rider who leaves ten minutes earlier
  on every rain day can keep the same peakedness. That is an inference from the definition.
- **What a rain day is.** The paper does not say how rain was measured, at which station, or
  whether a day, an hour or a journey was classed as rainy.
- **How the rain-day values were computed.** It is not stated whether each pair's rain-day
  distribution was built from its rain-day journeys alone, or whether the 50-journey threshold
  applied within it. Fewer journeys per distribution would by itself tend to raise peakedness.
  That is an inference.
- **That the differences are or are not real.** No test or interval is given for Figure 11.
- **The behaviour of riders who leave the bus in rain.** Only regular riders' journeys are
  measured; journeys not made, or made by another mode, on rain days do not enter.

## What else it holds, unread

The appendices compare peakedness with standard deviation and entropy (A), relate it to
Birnbaum's relative peakedness (B) and the peak hour factor (C), analyse the window choice (D),
and compare departure with arrival peakedness (E) and destination zones (F). Their headings do
not mention weather; they were not read.

## Defects

- **The rain comparison is not described.** A result reported in the abstract and the
  conclusion rests on a figure whose rain classification is never defined.

## Access constraints

arXiv version 2 is under CC BY-NC-ND 4.0. The journal version is listed by OpenAlex as hybrid open
access; it was not retrieved.

## Currency

Go card data July 2015 to June 2016. Preprint of September 2024, revised May 2025.
