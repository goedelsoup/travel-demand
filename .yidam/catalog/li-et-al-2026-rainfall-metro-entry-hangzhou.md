---
name: Li, Wang, Yue, Ma, Yang & Chen 2026 — Stage-Specific Metro Entry Ridership Responses to Frequent Light-to-Moderate Rainfall, Hangzhou
description: "Systems 14(9), 1097, open access under CC BY. Hourly entries at 80 Hangzhou Metro stations on 18 weekdays of January 2019, from fare-gate records, against gridded hourly rain averaged within 10 km of each station. A Bayesian negative binomial model with a station-hour dry baseline as offset. At balanced stations off-peak, entries are 4.95% lower in the first hour of rain, 6.82% lower in later rain hours, and still 3.02% lower in the first dry hour after rain, so no rebound of delayed trips shows in that hour. Stations whose morning flow is mostly entries lose more (6.97%, 8.82%, 5.83%). In the evening peak the rain-hour and post-rain associations turn positive (+3.74%, +2.56%, +4.42%). The morning-peak combined associations are not reported. 24 rain events, all light, in one winter month; associations, not causal effects; no individual travellers are followed. Read in full from the publisher PDF."
type: paper
obtained: true
retrieved: 2026-10-20
ttl_days: 365
location:
  - kind: identifier
    value: doi:10.3390/systems14091097
    description: Li, Wang, Yue, Ma, Yang & Chen 2026, Systems 14(9), 1097
  - kind: url
    value: https://mdpi-res.com/d_attachment/systems/systems-14-01097/article_deploy/systems-14-01097.pdf
    description: Publisher PDF from MDPI's file host (read)
  - kind: url
    value: https://www.mdpi.com/2079-8954/14/9/1097
    description: Publisher article page
---

# Li, Wang, Yue, Ma, Yang & Chen 2026

## What it is

Yang Li, Wei Wang, Yifan Yue, Xinwei Ma, Yu Yang and Jun Chen, "Stage-Specific Metro Entry
Ridership Responses to Frequent Light-to-Moderate Rainfall Across Station Ridership-Rhythm
Types: Evidence from Hangzhou, China", *Systems* 14(9), 1097, published 4 September 2026.
Peer-reviewed, licensed CC BY. The authors are at Southeast University, City University of Hong
Kong, Hebei University of Technology and Suzhou Polytechnic University. Funded by China's
National Key R&D Program.

It asks how hourly metro entries change when rain begins, while it continues, and in the first
hour after it stops, and whether that differs between stations with different daily flow
patterns.

## What was read

The publisher PDF, 35 pages, 3,739,773 bytes, sha256 d137bf6a…7acc. Read in full, appendices
and references included, from extracted text. The figures were not rendered; figure contents
below are those the text states.

## What it establishes

- **Data** (section 3).
  - Fare-gate (AFC) records for Hangzhou Metro lines 1, 2 and 4, 80 stations, 1–25 January
    2019, 06:00–23:00. New Year's Day and weekends are dropped. Entries and exits are counted
    per station, date and hour: 25,920 observations over 18 weekdays and 18 hours a day. Mean
    hourly entries 838.64.
  - Rain and temperature are hourly gridded data from the China Meteorological Data Service
    Center, at about 7 km by 7 km, averaged over every grid point within 10 km of a station.
    Of 162 grid cells, 38 feed the station buffers, and the buffers overlap.
- **Rain stages** (section 3.2). An hour of 0.25–7.5 mm is rain; none exceeds 7.5 mm. The first
  rain hour after a dry one is onset, later consecutive rain hours are continuation, and the
  first dry hour after rain is the first post-rain hour. Stages are set on the full 24-hour
  series, so rain that began before 06:00 is not counted as onset.
  - 1,637 onset, 2,876 continuation and 1,388 first-post-rain observations; 17.41% of the panel
    is rain.
  - These rest on 24 distinct rain events. Median duration 2 h (range 1–25 h), median mean
    intensity 0.64 mm/h, median total 1.08 mm (Table 3). Four events began in the morning peak.
  - Onset in the morning peak is rare: 16 station-hours in all, one at balanced stations
    (Table 2). The authors say to read those estimates cautiously.
- **Peaks** (section 3.3). From dry weekday profiles, the morning peak is the hours starting
  07:00–09:00 and the evening peak 16:00–18:00.
- **Station types** (section 5.1). A Gaussian mixture on dry-day morning and evening entry–exit
  imbalances picks three types: 28 destination-oriented stations (morning exits, evening
  entries), 10 balanced and 42 origin-oriented (morning entries, evening exits).
- **Model** (section 4.3). Negative binomial, estimated in PyMC. The offset is the log of the
  mean dry-hour entries at the same station and hour on other dates. Terms: rain stage, station
  type and their interactions, hourly temperature, morning- and evening-peak dummies and their
  interactions with rain stage, and station and date random intercepts. Converged (R̂ ≤ 1.01,
  no divergences; Table 8).
- **Rain at balanced stations, off-peak** (Table A2). Expected entries change by −4.95% at
  onset (95% interval −6.82 to −3.19), −6.82% in continuation (−8.34 to −5.36), and −3.02% in
  the first post-rain hour (−5.07 to −1.01).
- **By station type, off-peak** (section 5.2.3, Table A5).

  | | Onset | Continuation | First post-rain hour |
  |---|---|---|---|
  | Destination-oriented | −3.92% | −5.86% | −4.55% |
  | Balanced | −4.95% | −6.82% | −3.02% |
  | Origin-oriented | −6.97% | −8.82% | −5.83% |

  Origin-oriented stations lose about 2 points more than balanced ones in all three stages, with
  intervals clear of zero (Table A3). The authors suggest these stations carry more trips from
  home, which may be more open to access inconvenience and retiming, and say land-use and
  purpose data would be needed to check it.
- **Evening peak** (section 5.2.3, Table A2). At balanced stations the associations turn
  positive: +3.74% at onset, +2.56% in continuation and +4.42% in the first post-rain hour. The
  interaction terms are +9.18%, +10.02% and +7.61%. For the morning peak they are +6.37%
  (interval −0.48 to 13.31), +2.39% and +0.11%. The text reports no combined morning-peak
  association. The authors offer two readings for the evening, less flexible return trips and
  a shift to the metro from exposed modes, and say their data cannot tell them apart.
- **Continuation against onset** (sections 5.2.4–5.2.6, Table A7). Continuation is about 1.9
  points more negative than onset. That gap survives an episode random intercept and current
  rain intensity. It shrinks to about −0.3 points, with intervals spanning zero, once
  cumulative rain is added. The authors read rain stage as a marker of how far an episode has
  run, not as a separate effect.
- **Temperature split** (Table 9). On the nine warmer days the losses are −13.30%, −14.51% and
  −16.57%; on the nine colder days, −2.75%, −4.08% and −2.03%. The warm post-rain estimate
  rests on 65 observations.
- **Authors' reading of the post-rain hour** (section 6.1). Entries have not returned to the
  dry level an hour after rain. Released delayed trips and trips cancelled or moved earlier may
  offset each other there. Only the first post-rain hour is modelled, so the full recovery
  path is not known.

## What it does not establish

- **Individual retiming.** Counts are of station entries per hour. No traveller is followed, so
  a trip moved by an hour and a trip not made look the same. The authors say individual
  departure-time adjustments were not observed.
- **The morning-peak effect in rain.** Combining the posterior means multiplicatively gives
  about −4.6% for later rain hours and about −2.9% for the post-rain hour at balanced stations
  in the morning peak, and about +1.1% at onset. These are calculations from posterior means,
  not draw-wise posteriors, and the onset figure rests on one station-hour. This is an
  inference. The same method reproduces the paper's evening figures to within 0.06 points.
- **Where lost entries went.** Exits are not modelled, and other modes are not observed. Fewer
  entries may be trips moved outside the hour, moved to another mode, or not made.
- **Causation.** The authors call the results associations.
- **Rain beyond light rain, or other seasons.** All rain was under 7.5 mm/h, in one winter month
  averaging 3.24 °C. The authors warn against year-round generalisation.
- **Independent rain evidence of the stated size.** 25,920 observations rest on 24 rain events.
  The authors say so.

## What else it holds, unread

It cites Najafabadi et al. 2019 on Manhattan subway ridership and rain events, Zhou et al. 2017
on Shenzhen, Arana et al. 2014 on Gipuzkoa smart cards, Wu & Liao 2020 on Beijing mode choice,
Jiang & Cai 2023 on three Chinese megacities, Li et al. 2018 on Nanjing, Singhal et al. 2014
on New York, Abad, Schwanen & Fillone 2020 on Metro Manila flooding, and Tao et al. 2018, which
this corpus holds. None were read for this entry.

## Defects

- **The Highlights keep template instructions.** They print "Please indicate how your work
  links to systems science…" and "What are the main findings…" as text.
- **"Station-matched" weather.** The abstract calls the weather station-matched. It is gridded
  data at about 7 km averaged within 10 km of each station, with buffers overlapping, so nearby
  stations share most of their rain values.
- **The conclusion overstates one contrast.** It says origin-oriented stations were more
  negative across all three stages. In the post-rain hour, their contrast with
  destination-oriented stations has an interval spanning zero (−0.22 to 2.86, Table A3).
- **Morning-peak results are not reported** as combined associations, though the evening ones
  are.
- **Zero counts.** The model predicts about a quarter of the observed zero-entry hours
  (section 5.2.2).
- **Collinearity.** The rain-stage indicators have VIFs of 8.5–8.9 (Table 7).
- **Data age.** The data are from January 2019, seven years before publication, and are
  available only on request.

## Access constraints

Open access under CC BY. Read from MDPI's file host; the www.mdpi.com PDF link refuses
automated download. OpenAlex lists one author as "Yang Yu"; the PDF and the author
contributions give Yu Yang.

## Currency

1–25 January 2019, Hangzhou Metro lines 1, 2 and 4.
