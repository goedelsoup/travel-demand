---
name: "Tu 2008 — Monitoring Travel Time Reliability on Freeways (TU Delft doctoral dissertation, TRAIL Thesis Series T2008/7, read from the TU Delft repository copy)"
description: "Huizhao Tu's dissertation, supervised by van Zuylen and van Lint, on travel-time reliability on Dutch freeways from Regiolab-Delft loop data. It measures travel-time variability by the 90th-minus-10th percentile spread, not the standard deviation, quoting that the 90th percentile combines average travel time and its variability into one number. Its unreliability measure weights the spread before and after traffic breakdown by the probability of breakdown, all as functions of 10-minute inflow per lane, and it fits a function of inflow alone (the TLZ function) for dynamic traffic assignment. The distributions are of route travel times pooled within inflow bins over 2004, not day-to-day at a fixed departure time. It reports, from van Lint et al. 2008, that on the A20 the coefficient of variation flags 41% of day-of-week and time-of-day periods as unreliable against 12% for a skew-width measure. In its assignment example it prices the percentile spread with a reliability ratio of 1.2 taken loosely from standard-deviation studies, and says whether a value of standard deviation is valid for percentile travel time 'should be further studied'. No standard deviation is paired with a percentile. Front matter, chapter 2 to section 2.3.1, chapter 3 section 3.3.2's measure, chapter 4 to section 4.6.1, chapter 6 to section 6.4 and section 7.2 were read."
type: report
obtained: true
retrieved: 2026-10-20
ttl_days: 365
location:
  - kind: url
    value: https://repository.tudelft.nl/file/File_351b8129-e98e-4e90-9783-49414b41e484
    description: the dissertation PDF as served by the TU Delft repository, 192 pages (parts read, listed below)
---

# Tu 2008, Monitoring Travel Time Reliability on Freeways

## What it is

Huizhao Tu, *Monitoring Travel Time Reliability on Freeways*, doctoral dissertation, Delft
University of Technology, defended 15 April 2008. Promotor H.J. van Zuylen; J.W.C. van Lint on
the committee and named in the preface as daily supervisor. TRAIL Thesis Series T2008/7,
ISBN 978-90-5584-101-1. The research ran from November 2003 to March 2008, funded first by the
Sino-Netherlands ITS training centre and from 2005 by the ATMO project under TRANSUMO.

The skew and width measures it reviews are those of
[van Lint, Tu & van Zuylen 2004](van-lint-tu-van-zuylen-2004-travel-time-reliability-freeways.md),
of which Tu is a co-author.

## What was read

The PDF: 192 pages, 4,848,200 bytes, sha256
d036f445fbd52e76f9cd2a026978fd7f3590fb94838ecd26de0c23357e08b931, assembled 13–17 March 2008.
Read from extracted text: the title pages, preface and contents; printed pp. 13–20 (sections
2.2.3–2.3.1); p. 46 (the variability measure, Eq. 3.10); pp. 53–70 (sections 4.2.2–4.6.1);
pp. 94 and 108 in passing; pp. 115–119 (sections 6.1–6.4); and pp. 127–128 (section 7.2).
Printed page numbers are the PDF's minus 20, and they are the numbers cited here. Equations came
through garbled and were read with the surrounding words; figures came through only as captions
and axis labels.

## What it establishes

- **Measures of reliability disagree** (pp. 15–18). A review sorts measures into statistical
  range (standard deviation windows, coefficient of variation), buffer time, tardy-trip,
  probabilistic and skew-width. On the A20, after van Lint et al. (2008), the coefficient of
  variation marks 41% of time-of-day and day-of-week periods from 6:00 to 20:00 unreliable at a
  threshold of 0.25, against 12% for the skew-width unreliability index UIr; the coefficient of
  variation "assigns 4 to 5 times more TOD periods unreliable". "Different measures therefore
  give very different answers."
- **The variability measure is a percentile spread** (p. 46, Eq. 3.10). Travel-time
  variability is TT90 − TT10, because "percentile travel time is a better performance indicator
  in terms of travel time reliability than standard deviation or variance", quoting Chen et al.
  (2003): the 90th percentile is "a meaningful way of combining the effect of both average
  travel time and its variability (standard deviation) into one number".
- **Distributions are binned by inflow, not by departure time** (pp. 53–56, 61–64). Travel
  times are route times estimated from loop speeds by the PLSB trajectory method, 10-minute
  aggregates, 2004, on six Regiolab-Delft corridors of 9.7–17.3 km on the A12, A13, A15 and A20.
  Percentiles are taken within inflow bins 60 veh/h/ln wide, each needing at least 1,200
  observations. On the A12 eastbound the spread is 6.6 s/km, 20% of free-flow travel time, below
  1,500 veh/h/ln; 13 s/km at 1,800; and 100 s/km at 2,400 (p. 66).
- **Unreliability adds the probability of breakdown** (pp. 57, 65–67). Unreliability is the
  spread before breakdown weighted by one minus the probability of breakdown, plus the spread
  after breakdown weighted by that probability. Above a critical inflow it rises sharply; the
  fitted TLZ function's thresholds are 900–1,440 veh/h/ln, with mean absolute relative errors
  of 10–30% (Table 4.4).
- **A percentile spread priced at a standard-deviation value** (p. 118). The two-link assignment
  example uses a value of unreliability of 1.2 against a value of time of 1, "for the simplicity
  sake", after noting that de Jong et al. (2006) recommend 0.8 for car per unit of standard
  deviation. "Whether the value of standard deviation is valid for the percentile travel time
  should be further studied."
- **Route unreliability is not a sum** (p. 128). "The unreliability of a route can not be simply
  conceived as the sum of the unreliability of each of its subsections, due to the strong
  cross-correlations of traffic over space and time." How to define and measure variability "is
  still wide open".

## What it does not establish

- **Any standard deviation beside a percentile** of the same distribution, in what was read, and
  so any conversion between them. The promise on p. 46 of "further empirical analysis in section
  4.5.2" of percentiles against standard deviation is not kept there: section 4.5.2 reports
  percentiles only.
- **Day-to-day variation at a fixed departure time.** Pooling by inflow mixes times of day and
  days whose inflow is alike.
- **A value of reliability for the percentile spread.** The 1.2 is chosen for the example.

## What else it holds, unread

Chapter 1; chapter 3 beyond the variability measure; sections 4.6.2–4.8 (validation on 2005
data and the discussion of the 10-minute interval); chapter 5 (road geometry, weather, speed
limits and accidents), apart from pp. 94 and 108; sections 6.5–6.6; section 7.1; the appendices
on Regiolab-Delft, travel-time estimation and data cleaning; the summaries and publication list.

## Defects

- **Width described two ways** (p. 16). The text calls width the distance between the 90th and
  50th percentiles relative to the median; Eq. 2.7 gives (TT90 − TT10)/TT50, as van Lint, Tu and
  van Zuylen (2004) do.
- **Unkept cross-reference** (p. 46). See above: section 4.5.2 holds no comparison with the
  standard deviation.
- **Free-flow travel time** (pp. 65–66). It is given as 33.3 s/km "if speed limit is 120km/h",
  and a few lines later as 30 s/km when the 6.6 s/km spread is called 20% of it. At 120 km/h a
  kilometre takes 30 s; 33.3 s/km is 108 km/h. [inference, from the arithmetic]
- **Route breakdown** (pp. 69, 128). Route breakdown occurs when "at least one section along the
  route breaks down" (p. 69), yet p. 128 calls the route's probability of breakdown "the product
  of the probability of traffic breakdown of adjacent sections"; with independence, the first
  gives one minus the product of the probabilities of no breakdown. [inference]
- **Typing errors.** "the man travel time", "standard variation", "schedule day approach",
  "ensuring sections", "putted", "rubbennecking", "Simth et al.".

## Access constraints

The TU Delft repository copy is open.

## Currency

Data 2004–2006, dissertation 2008. Later work by the same group, including van Lint, van Zuylen
and Tu (2008) in *Transportation Research Part A*, was not read.
