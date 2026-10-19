---
name: Fan, Guthrie & Levinson 2016 — Perception of Waiting Time at Transit Stops and Stations
description: "CTS Report 16-01, University of Minnesota, February 2016, open. Riders at 36 Twin Cities stops and stations were surveyed on board in summer 2013 and winter–spring 2014. Their estimated waits were set against waits observed on video, giving 822 valid responses. Log-log regressions of estimated on observed wait. A shelter shortens perceived short waits (−0.62 on ln estimated wait, interaction with ln observed wait +0.34). At a stop with no amenities, a 10-minute wait is predicted to be perceived as 21 minutes; a bench, shelter and real-time sign together bring estimates within about a minute of the real wait. The only weather terms are a hot-day dummy, a sub-freezing dummy and a winter dummy. Winter and sub-freezing are not significant. Rain is not measured. Perceived duration, not a valuation weight. Read in full from the CTS PDF."
type: report
obtained: true
retrieved: 2026-10-19
ttl_days: 365
location:
  - kind: url
    value: https://cts-d10resmod-prd.oit.umn.edu/pdf/cts-16-01.pdf
    description: CTS Report 16-01 PDF (read)
  - kind: identifier
    value: doi:10.1016/j.tra.2016.04.012
    description: The journal version, Fan, Guthrie & Levinson 2016, Transportation Research Part A 88, 251–264. Not read; its title, volume and pages were checked against OpenAlex.
---

# Fan, Guthrie & Levinson 2016

## What it is

Yingling Fan, Andrew Guthrie and David Levinson (University of Minnesota), *Perception of
Waiting Time at Transit Stops and Stations*. CTS Report 16-01, report #9 in the Transitway
Impacts Research Program, February 2016. A research report, not peer-reviewed as published here.

It asks how stop and station amenities, surroundings, season and rider traits change how long
riders think they waited, against how long they actually waited.

## What was read

The CTS PDF, 76 pages, 1,900,638 bytes, sha256 6b8234e3…7ba9. Read from extracted text: front
matter, executive summary and chapters 1–5 in full. The reference list and the
appendices, which hold the survey questionnaire and the audit instrument, were skimmed, not
read in full. The figures were not rendered, so figure values below are
those the text states.

## What it establishes

- **Data** (chapter 3, section 4 opening).
  - 36 sites across the Twin Cities: light rail, commuter rail and BRT stations, bus transit
    centres, and improved and unimproved curbside stops, urban and suburban.
  - Riders were recruited on board after boarding and asked "How many minutes do you think you
    waited". Their wait was timed from video at the stop.
  - July–August 2013 and February–April 2014. 986 responses: 482 summer, 504 winter or early
    spring, of which 325 had snow cover and 179 came after the thaw. 822 were valid.
  - Each site was audited for amenities, surroundings and security by two researchers, in both
    seasons.
- **Raw ratio** (section 4.1.1). Mean estimated wait 6.86 minutes, observed 5.81, a ratio of
  about 1.18. For observed waits up to 5 minutes, the median estimate-to-observed ratio is about
  1.3; for 5–10 minutes, close to 1 (Figure 4-8, as the text describes it).
- **Initial model** (Table 4-1, N=729, adjusted R² 0.33). ln(estimated wait) on ln(observed
  wait) 0.593, dummies and their interactions with ln(observed wait).
  - Bus shelter −1.980 (p<0.01), interaction +0.876 (p<0.01). Premium shelter −1.420 (p<0.01),
    interaction +0.608 (p<0.01).
  - Above-85 °F high: base −0.136 (n.s.), interaction +0.191 (p<0.1). A sub-freezing-high dummy
    was tried in earlier runs and was not significant; its coefficients are not shown.
- **Revised model** (Table 4-2, N=703, adjusted R² 0.32). ln(observed wait) 0.680.
  - Shelter, all types combined, −0.623 (p<0.01), interaction +0.339 (p<0.01).
  - Bench 0.258 (n.s.), interaction −0.206 (p<0.05). Real-time sign −0.294 (p<0.05),
    interaction n.s.
  - Female in a stop rated not or somewhat safe −0.674 (p<0.05), interaction +0.433 (p<0.01).
  - Winter trip −0.176, not significant. The authors call this interesting "considering
    Minnesota weather". The hot-day term is not in this model.
- **Predictions** (section 4.2). For a man aged 18–64 travelling to work in the morning peak on
  a summer day at a stop with no amenities, a 10-minute wait is perceived as 21 minutes and a
  2.5-minute wait as 8. With a bench alone, the 10-minute wait is perceived as 13 minutes. With
  a bench, shelter and real-time sign, estimates fall to within about a minute of observed
  waits. For a woman at an unimproved stop she rates unsafe, a 10-minute wait "seems to take
  nearly half an hour", and 15 minutes with all three amenities.
- **Authors' caveat on shelter** (chapter 5). Most responses came in a mild summer, when
  collection was cancelled on days forecast above 90 °F, or after the spring thaw. "An open-air
  bench may actually have been more pleasant in some cases than a sheltered one."

## What it does not establish

- **Any effect of rain.** No precipitation variable is in either model, and rain on the survey
  day is not recorded. The weather terms are a hot-day dummy, a sub-freezing dummy and a season
  dummy.
- **A weight on waiting time.** The outcome is perceived duration. How much a minute of
  waiting is worth against in-vehicle time, or how that changes with exposure, is not
  estimated. A perceived-to-actual ratio of 2 is not the same quantity as a wait-time
  multiplier of 2. This is an inference.
- **Shelter in bad weather.** The shelter effect was estimated mostly in mild conditions, so it
  says little about shelter in rain. This is an inference, in line with the authors' own caveat.
- **Effects on ridership or mode choice.** The authors say so.

## What else it holds, unread

Table 2-1 reviews waiting-time ratios from earlier studies, including Parsons Brinckerhoff
Quade & Douglas 1993's Twin Cities figure of 4.36 minutes of in-vehicle time per minute of
waiting, Horowitz 1981, Dziekan & Kottenhoff 2007 and Watkins et al. 2011. The journal version
(TR-A 88) was not read.

## Defects

- **Two headline ratios.** The abstract says waits at stops with no amenities are perceived as
  "at least 1.3 times" as long as they are; the executive summary says "twice as long or
  longer". The first matches the raw median for short waits, the second the model prediction for
  a 10-minute wait at a stop with no amenities. This is an inference.
- **Observation counts.** The revised model's 703 is called "16 fewer" than the initial model's
  729, which is 26.
- **Unresolved cross-references.** The literature review prints "Error! Reference source not
  found." in place of a table reference, and the results cite a "Figure 1a" that does not exist.
- **The winter dummy** spans snow cover and post-thaw days alike, so it is a coarse weather
  control.
- **Ages were estimated by observers**, not reported, for the age variables.

## Access constraints

Open from the CTS site. The ScienceDirect journal version was not obtained.

## Currency

July–August 2013 and February–April 2014, the Twin Cities, Minnesota.
