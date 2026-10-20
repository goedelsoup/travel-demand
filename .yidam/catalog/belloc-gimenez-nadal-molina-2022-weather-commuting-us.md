---
name: Belloc, Gimenez-Nadal & Molina 2022 — Weather Conditions and Daily Commuting
description: "IZA Discussion Paper 15661, October 2022, open on EconStor. American Time Use Survey diaries, 2003–2019, of 19,317 employees on a work day in the 402 counties the survey identifies, matched to daily NOAA station weather averaged by county. OLS with year, month, weekday and occupation fixed effects, no county fixed effects. On a rainy day the share of commuting minutes by car is 2.092 points higher (mean 92.6%), by public transport 1.128 points lower (mean 3.4%) and on foot 0.731 points lower (mean 3.3%); bicycle and total commuting time do not change significantly. The car and transit shifts are about three times larger in the Northeast and Midwest than in the South and West. Cross-sectional, one diary day per worker, a share of minutes rather than of trips, and the weather units are probably mislabelled. Not peer reviewed. Read in full."
type: report
obtained: true
retrieved: 2026-10-20
ttl_days: 365
location:
  - kind: identifier
    value: hdl:10419/267398
    description: Belloc, Gimenez-Nadal & Molina 2022, IZA Discussion Paper 15661, on EconStor
  - kind: url
    value: https://www.econstor.eu/bitstream/10419/267398/1/dp15661.pdf
    description: Discussion paper PDF on EconStor (read)
  - kind: url
    value: https://docs.iza.org/dp15661.pdf
    description: The same discussion paper on IZA's site
---

# Belloc, Gimenez-Nadal & Molina 2022

## What it is

Ignacio Belloc, José Ignacio Gimenez-Nadal and José Alberto Molina (University of Zaragoza and
IEDIS; Gimenez-Nadal and Molina also IZA), "Weather Conditions and Daily Commuting", IZA
Discussion Paper No. 15661, October 2022. Funded by the Government of Aragón (S32_20R) and
Spain's Ministry of Science and Innovation (PID2019-108348RA-I00). A discussion paper:
preliminary and not peer reviewed.

It asks whether daily rain, snow and temperature change how long US workers commute and by
which modes.

## What was read

The EconStor PDF, 51 pages, 866,518 bytes, sha256 50bb3905…5db6. Read in full, tables and
appendix included, from extracted text. Figures A1 and A2 were read only as their extracted
axis labels.

## What it establishes

- **Data** (section 3).
  - American Time Use Survey diaries, 2003–2019: one diary day per respondent, by telephone.
    Employees aged 16–65 on a day with at least 60 minutes of paid work. The self-employed,
    holidays and workers with no commuting that day are dropped, leaving 47,355 workers.
  - The survey names a respondent's county only where it has more than 100,000 inhabitants.
    That limits the analysis to 402 counties and 19,317 workers with weather data.
  - Weather is daily precipitation, snowfall and maximum temperature from NOAA's National
    Climatic Data Center stations, averaged over the stations in each county. A rainy day is
    precipitation of at least 0.1 inches, following Connolly 2008.
- **Outcomes** (section 3). Minutes of commuting that day (time-use code 180501), and the share
  of those minutes by car, public transport (bus, subway or train, boat, taxi, airplane),
  walking and bicycle. Mean commute 45.604 minutes; shares 92.583% car, 3.372% public, 3.345%
  walking, 0.700% bicycle (Table 1).
- **Model** (section 4). OLS with year, month and day-of-week fixed effects, 21 occupation fixed
  effects, demographic and job controls, survey weights and robust standard errors. There are
  no county fixed effects.
- **Rain** (Table 2). A rainy day goes with:

  | Outcome | Coefficient (SE) |
  |---|---|
  | Total commuting, minutes | −0.329 (0.731), not significant |
  | % car | +2.092 (0.483), p < 0.01 |
  | % public | −1.128 (0.312), p < 0.01 |
  | % walking | −0.731 (0.313), p < 0.05 |
  | % bicycle | −0.233 (0.173), not significant |

  Each inch of snow goes with +0.146 points by car and −0.072 and −0.071 points by public
  transport and walking; each °F of maximum temperature with +0.170, −0.096 and −0.069. The car
  regression explains little of the variation (R² 0.042).
- **Rain bands** (Table 4). With precipitation in bands, the public-transport share is lower in
  most bands. Walking is significantly lower only in the top band, labelled more than 0.9
  inches: car +2.069, public −0.971, walking −0.806, all p < 0.01.
- **By region** (Table 6). In the warmer South and West (11,876 workers) rain goes with car
  +1.286 and public −0.642 (both p < 0.05) and walking −0.455 (not significant). In the colder
  Northeast and Midwest (7,441 workers) it goes with car +3.722, public −2.324 (both p < 0.01)
  and walking −1.170 (p < 0.05). The authors conclude rain has a greater impact in colder places.
- **Robustness** (Tables A3–A7). The car coefficient stays between +1.99 and +2.23 without
  public-sector workers, with full-time workers only and without earnings. With average rather
  than maximum temperature it is +1.563 (public −0.828). The previous day's rain is not
  significant (car +0.624) beside the same day's (car +1.765).

## What it does not establish

- **A change in mode choice per trip.** The outcome is the share of a worker's commuting minutes
  by each mode on one day. A worker who drives on a rainy day and takes the train on a dry one
  is never observed; the comparison is between workers. Points of minutes are not points of
  trips. That is an inference.
- **A causal effect within a county.** The abstract speaks of variation within counties, but
  the model has no county fixed effects, so rainy places and dry places are compared alongside
  rainy and dry days. The authors call identification limited by the cross-section.
- **That workers do not plan their commute.** The authors read the null lagged-rain term as
  suggesting that workers do not plan their commute. A null coefficient on yesterday's rain says
  nothing about planning on the day. That is an inference.
- **The size of a rain day.** See the units defect below. What "rainy day" means in millimetres
  is uncertain.
- **Mode switches outside the commute, or trips not made.** Only workers who worked and
  commuted that day are kept.

## What else it holds, unread

It cites Connolly 2008 on rain and time use, Aaheim & Hauge 2005 on Bergen, Liu et al. 2015 on
Swedish mode choice and weather, Creemers et al. 2015 on Flanders, and Guo et al. 2007 on
Chicago transit ridership. It also cites Cools et al. 2010, Heinen et al. 2011 and Böcker et
al. 2017, which this corpus holds. None were read for this entry.

## Defects

- **The weather units are probably wrong.** Mean precipitation is given as 10.833 inches a day
  (SD 29.5), 48.6% of worker-days are rainy, and 35–45% fall in the band of more than 0.9
  inches (Table A8). Figure A1's maximum-temperature axis runs to 700 and Figure A2's
  precipitation axis to 750, while the mean maximum temperature is reported as 69.34°F. NOAA's
  daily station records are stored in tenths of a millimetre and tenths of a degree Celsius;
  that is outside knowledge, not checked for this entry. If
  precipitation is in tenths of a millimetre, the 0.1 threshold is any measurable rain and the
  band labels do not mean inches. That is an inference; the paper does not say.
- **The sample counts do not reconcile.** 47,355 minus the 26,948 respondents said to be lost
  is 20,407, not 19,317.
- **"Native" is defined two ways.** Section 3 defines the native dummy as "being a naturalized
  US citizen", and a few lines later describes 77% of workers as "native citizens born in the
  US".
- **The significance of the correlations is stated two ways.** Section 3 calls the rain and
  temperature correlations with the public-transport and walking shares significant at 95%,
  then says all of them are significant at 99%.
- **Points are written as percent.** The text reports "an increase of 2.092%" in the car share;
  it is 2.092 percentage points of a 92.6% share.

## Access constraints

Open on EconStor and on IZA's site. EconStor's terms of use apply; no Creative Commons licence
is shown in the PDF.

## Currency

American Time Use Survey diaries, 2003–2019. Released October 2022.
