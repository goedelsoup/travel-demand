---
name: "Sabir 2011 — Weather and travel behaviour"
description: "PhD dissertation, Vrije Universiteit Amsterdam (Department of Spatial Economics), defended 23 May 2011, open in the VU Research Portal. Dutch national travel surveys (OVG/MON) 1996–2005, one diary day per person spread over the year, matched to hourly KNMI weather from 32 stations. Chapter 4 fits multinomial logits of six modes with weather in the hour of departure at the station nearest the origin: over all trips, rain above 0.1 mm in that hour goes with a bicycle share 3.2 points lower and a car share 3.9 points higher. Chapter 3's negative binomial trip counts with day fixed effects find total daily trips barely moved by weather, cycling the most sensitive mode, and commuting hardly affected. Chapter 5 finds rain slows car commuting on congested routes in the evening peak and reports, without estimates, no evidence that bad weather makes car commuters leave earlier in the morning. Significance is shown by bold and italics, which the extracted text loses. Contents, chapters 2.2, 3, 4, 5 and 8 read."
type: report
obtained: true
retrieved: 2026-10-20
ttl_days: 365
location:
  - kind: identifier
    value: hdl:1871/19500
    description: Sabir 2011, VU Amsterdam handle
  - kind: url
    value: https://research.vu.nl/en/publications/weather-and-travel-behaviour/
    description: VU Research Portal record
  - kind: url
    value: https://research.vu.nl/ws/files/42203407/complete%20dissertation.pdf
    description: Complete dissertation PDF in the VU Research Portal (read)
---

# Sabir 2011

## What it is

Muhammad Sabir, "Weather and travel behaviour", PhD dissertation, Vrije Universiteit Amsterdam,
Department of Spatial Economics, defended 23 May 2011. Promotor P. Rietveld, copromotor J.N. van
Ommeren. Published in the Tinbergen Institute Research Series. Funded by the Higher Education
Commission of Pakistan through Nuffic, Climate Changes Spatial Planning (A8), Knowledge for
Climate and Transumo. A doctoral dissertation, examined by a committee but not as a whole peer
reviewed; chapter 6 circulated as a Tinbergen Institute discussion paper.

It has three parts: weather in choices of destination, mode and amount of travel (chapters 2–4),
weather in the speed of commuting trips by car and public transport (chapters 5–6), and weather in
hourly road accidents (chapter 7).

## What was read

The portal PDF, 153 pages, 1,598,898 bytes, sha256 ae448ed8…c3cb, from extracted text. The portal
prepends its own cover page; the record lists the file as 2.1 MB, which the downloaded file is not.
Read: the contents, section 2.2 (data), chapter 3 (daily travel demand), chapter 4 (mode choice),
chapter 5 (car commuting speed, including the departure-time analysis in section 5.4.2) and
chapter 8 (summary, policy implications, future research). Not read: chapter 1 (introduction and
literature review), the rest of chapter 2 (beach trips), chapter 6 (public transport speed),
chapter 7 (road accidents), the appendices and the bibliography.

## What it establishes

- **Data** (section 2.2, chapters 3–4).
  - The OVG/MON national travel surveys of Statistics Netherlands, 1996–2005: each respondent
    reports one day, with days spread over the whole year, and trips located by municipality of
    origin and destination. After dropping missing values, about 1 million individuals and 3.5
    million trips.
  - KNMI hourly weather from 32 stations. The dissertation's 12–13 km "average distance" to a
    station is a calculation from the country's area divided into equal circles (footnote 6), not
    a measured distance.
- **Mode choice** (chapter 4). One multinomial logit per trip purpose and one for all trips; six
  modes (walking as reference, bicycle, car, bus/tram/metro, train, other), and every traveller is
  given the same six-mode choice set. Each trip takes the weather of its hour of departure at the
  station nearest its origin. Rain enters as minutes of precipitation in that hour and as dummies
  for up to 0.1 mm and above 0.1 mm. Controls include age, income, sex, car ownership, season,
  working day, urbanisation and peak-hour dummies (07:00–10:00, 16:00–19:00). Overall shares are
  walk 14.7%, bicycle 25.5%, car 49.2%, bus/tram/metro 3.5%, train 4.7%, other 2.4% (Table 4.1).
  Changes in probability for all trips (Table 4.6), percentage points against no precipitation:

  | Rain in the hour of departure | Walk | Bicycle | Car | Bus/tram/metro | Train |
  |---|---|---|---|---|---|
  | Up to 0.1 mm | −0.369 | −2.841 | +3.357 | +0.109 | +0.009 |
  | Above 0.1 mm | −0.520 | −3.203 | +3.920 | +0.200 | +0.023 |
  | Per minute of precipitation | +0.0004 | −0.066 | +0.064 | −0.0003 | −0.00001 |

  By purpose, rain above 0.1 mm moves commuting trips less (bicycle −1.212, car +1.359; Table
  4.3, and the text says most rain terms for commuting are insignificant), educational trips from
  the bicycle to both the car and bus/tram/metro (−3.481, +2.965, +0.769; Table 4.4), and
  recreational trips most (bicycle about −4, car about +5.5; Table 4.5). The conclusion says the
  shifts with temperature are larger than those with rain.
- **Daily travel demand** (chapter 3). Negative binomial models of trips per person-day with
  day-specific fixed effects, so that weather is identified across places on the same day;
  weather is the day's hourly values averaged with weights from the hourly distribution of
  trips. Precipitation above 0.1 mm goes with total trips −0.63%, walking −1.61%, cycling −7.89%,
  car +2.85%, bus/tram/metro +4.73% and train +2.90% (Table 3.1). The summary reads this as rain
  moving trips from the bicycle to public transport and the car, total travel demand not strongly
  influenced by weather, and commuting not affected.
- **Car commuting speed** (chapter 5, the 1996 survey only). Log-speed models with day,
  individual or hour fixed effects on about 42,500 car commuting trips. Rain has about no effect
  on its own, but on congested routes in the evening peak it lowers speed by 7–12% (interaction
  −0.068 to −0.122 across specifications; only the individual fixed-effects estimate is twice its
  standard error). Rain in the peaks raises the variance of speed between days but not within a
  day.
- **Departure time** (section 5.4.2). A semi-parametric duration model, by partial likelihood, of
  car drivers' morning departure between 06:00 and 12:00, with hourly weather. "Our estimates do
  not show any evidence that bad weather makes people depart earlier for work. In fact, we even
  find a small positive effect of snow on the departure time (workers leave about 5 minutes
  later)." No coefficients, standard errors or sample sizes are given.

## What it does not establish

- **How far rain moves departures.** The departure-time result is a sentence without estimates,
  for car commuters' morning departures in one year; it cannot be checked or sized from the
  text, and it is not about rain specifically.
- **Which coefficients are significant.** Chapters 3 and 4 mark significance by bold and
  italics, which the extracted text does not keep. Chapter 4 gives no standard errors.
- **Substitution among modes actually available.** Every traveller is given all six modes, with
  no availability by distance or car access beyond car ownership as a covariate; the
  multinomial logit also imposes proportional substitution. The percentage-point changes are
  shaped by both. That is an inference.
- **That travellers decide on the weather of the hour of departure.** It is assumed (section
  4.2.1), not tested; station weather up to tens of kilometres away is matched to municipality
  origins.
- **Departure-time or trip-timing shifts within the day** in the mode-choice or demand models,
  where the hour of departure is a control.

## What else it holds, unread

Chapter 1 reviews the literature on weather and travel. Chapter 2 models summer leisure trips to
the beach by nested logit; chapter 6 the speed of public transport commuting trips in 2004–2005;
chapter 7 hourly road accidents in 2000–2009. None were read for this entry.

## Defects

- **Three different sample sizes for chapter 5.** The text gives 42,534 car commuting trips by
  17,248 commuters, the speed table 42,435 and the appendix 45,534.
- **The rain welfare share is stated two ways.** Section 5.4 puts the welfare loss of rain on
  congested routes in the evening peak at 7–12% of total commuting costs; the chapter 5
  conclusions and chapter 8 put it at 9–12%.
- **A wind welfare calculation is misprinted.** It is written as 0.41 × 0.07 × €8 = €0.07, which
  holds only with 0.02 in place of 0.07. That is an inference.
- **The chapter 3 notes invert the wind reference.** The notes to Table 3.2 give the reference
  as "greater than 6 Bft"; the variable is a dummy for 6 Bft or more. One chapter 3 table is
  captioned "Table 1".
- **Data cross-references point to the wrong section.** Chapters 3 and 4 cite section 2.3 for
  the data; the data are in section 2.2.
- **The chapter 3 text and table disagree on rain minutes.** The text gives ten minutes of rain
  as raising car trips by 0.7%; Table 3.1's 0.06% per minute gives 0.6%. That is an inference.

## Access constraints

Open in the VU Research Portal. The cover page allows downloading and printing one copy for
private study or research and no further distribution; the URL may be shared. The portal's file
path sits behind a browser check that a plain request does not pass.

## Currency

OVG/MON surveys 1996–2005 (chapter 5: 1996; chapter 6: 2004–2005; chapter 7: 2000–2009).
Dissertation of May 2011.
