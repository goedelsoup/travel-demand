---
name: "Faber 2019 — The influence of weather on travel behaviour: a multi-method analysis"
description: "TU Delft MSc thesis (Engineering and Policy Analysis), August 2019, open in the TU Delft repository. Netherlands Mobility Panel diaries 2013–2017 (autumn, three days per person) matched to 10-minute KNMI station weather at the nearest station within 30 km. Chapter 4 compares nine ways of attaching weather to a trip in one multinomial logit of car, transit, bicycle and walking: a whole-day average weighted by when trips are made fits best (log-likelihood −57,649 against −57,744 for weather at departure; no weather −57,896), but the gain is tiny and out-of-sample hit rates on the 2018 wave do not favour it. Only the negative effect of rain on cycling is consistent across the nine, and larger with day-based weather (−0.127 against −0.074 per standard deviation). Chapter 5's negative binomial trip counts per person-day show a standard deviation of weighted daily rain (0.19 mm/h) going with 4.3% fewer bicycle trips and 2.7% more car trips, with total trips unchanged. The thesis notes that station rain is imprecise enough that day-based weather may fit better only because it blurs matching error. Significance in chapter 4 is shown by bold, which the extracted text loses, and the stated choice count does not fit the stated null log-likelihood. Chapters 3, 4, 5 and 7 and appendix A read."
type: report
obtained: true
retrieved: 2026-10-20
ttl_days: 365
location:
  - kind: identifier
    value: uuid:fb027b18-4551-4d18-b806-b3596e8ec758
    description: Faber 2019, TU Delft repository identifier
  - kind: url
    value: https://repository.tudelft.nl/record/uuid:fb027b18-4551-4d18-b806-b3596e8ec758
    description: TU Delft repository record
  - kind: url
    value: https://repository.tudelft.nl/file/File_82233584-2b9f-4b24-a8c2-c03f9d7f4bcc
    description: Thesis PDF in the TU Delft repository (read)
---

# Faber 2019

## What it is

Roel Faber, "The influence of weather on travel behaviour – a multi-method analysis", MSc
thesis in Engineering and Policy Analysis, Faculty of Technology, Policy and Management, Delft
University of Technology, graduated 26 August 2019. Supervised by Eric Molin (chair), Maarten
Kroesen and Hadi Asghari, with Olaf Jonkeren and Mathijs de Haas of the KiM Netherlands
Institute for Transport Policy Analysis. A master's thesis, not peer reviewed.

It asks how weather can be attached to trips, how combined weather changes the number of trips
by mode, and how weather sensitivity differs between groups of travellers. Its latent-class
chapter 6 is the work published as Faber et al. 2022, which this corpus holds as
[Faber et al. 2022](faber-et-al-2022-weather-modality-styles.md).

## What was read

The repository PDF, 146 pages, 9,043,433 bytes, sha256 b5e46468…d325, from extracted text. Read:
the front matter and contents, chapter 3 (data), chapter 4 (weather in decision-making),
chapter 5 (travel demand), chapter 7 (conclusions, discussion, limitations, recommendations)
and appendix A (weather data and matching). Not read: chapters 1 and 2 (introduction and
literature review), chapter 6 (latent classes), appendix B and the bibliography. Figures were
read only as their captions.

## What it establishes

- **Data** (chapter 3, appendix A).
  - The Netherlands Mobility Panel (MPN), waves 2013–2017: three-day travel diaries kept in the
    weeks before and after the autumn school holiday, September to November. The 2018 wave is
    held out as a test set.
  - Weather is KNMI's open, unvalidated 10-minute station data from about 50 stations. A trip's
    four-digit postcode area is reduced to the mean coordinates of its addresses and takes the
    nearest station with data within 30 km; mean distances are 12.8–14.1 km by variable.
  - Only home-based trips are kept for mode choice, because more than 90% of trips not from
    home use the mode of the trip from home (Table 3.3). Walking is available up to 10 km,
    cycling up to 20 km, and transit unless it is missing or much slower than the car.
- **Nine ways of attaching weather** (chapter 4, Table 4.1). At departure at the origin or the
  destination; one- and two-hour windows around or before departure; a daily average; a daily
  average weighted by the hourly distribution of trips ("weighted daily"); and the morning
  (06:30–09:30) or afternoon (15:30–19:00) peak. Rain under the different methods correlates
  weakly (origin against weighted daily 0.24), temperature and wind strongly (above 0.8).
- **Fit** (chapter 4, Tables 4.4–4.6). One multinomial logit per method, car as reference,
  standardised weather variables:

  | Weather attached by | Log-likelihood | Hit rate, 2018 wave |
  |---|---|---|
  | No weather | −57,896 | 0.5695 |
  | At departure, origin | −57,744 | 0.5706 |
  | At departure, destination | −57,743 | 0.5707 |
  | 1 h before departure | −57,703 | 0.5714 |
  | 1 h around departure | −57,722 | 0.5710 |
  | 2 h around departure | −57,700 | 0.5709 |
  | Daily | −57,722 | 0.5711 |
  | Weighted daily | −57,649 | 0.5700 |
  | Morning peak | −57,707 | 0.5719 |
  | Afternoon peak | −57,713 | 0.5691 |

  Rho-squared rises from 0.260 without weather to 0.262–0.263. By the Ben-Akiva and Swait test
  weighted daily beats the next model at p < 0.001.
- **Rain coefficients against car** (chapter 4, Table 4.4), per standard deviation:

  | Weather attached by | Transit | Bicycle | Walk |
  |---|---|---|---|
  | At departure, origin | −0.017 | −0.074 | −0.027 |
  | At departure, destination | −0.157 | −0.074 | +0.013 |
  | Weighted daily | −0.063 | −0.127 | −0.047 |
  | Morning peak | −0.121 | −0.109 | −0.032 |
  | Afternoon peak | +0.014 | −0.053 | −0.016 |

  The author calls the negative cycling term the only consistent rain finding, slightly stronger
  with day-based weather, "indicating that rainy days in general dissuade bicycling use". With
  weather at the time of the trip, temperature lowers transit's share; with day-based weather it
  does not, which the author attributes to colder peak hours, when transit is used more.
- **Trip counts** (chapter 5, Tables 5.6, 5.8, 5.9). Negative binomial models of trips per
  person-day, weather as the weighted daily average at home, averaged with the work location
  when work was visited. One standard deviation of rain is 0.19 mm/h. In the linear model it
  goes with total trips +0.13%, car +2.67%, transit −1.90% (n.s.), bicycle −4.27% and walking
  +0.02%. The author reads this as rain substituting the car for the bicycle without changing
  total travel, while temperature, sunshine and wind change total travel.
- **Nonlinear models** (chapter 5, Tables 5.7, 5.10, 5.13). By AIC and BIC the best model for
  cycling has weather interactions, for walking and total trips interactions and squares, for the
  car the linear model and for transit no weather at all. In the best models the marginal effect
  of rain on cycling turns positive (+2.69%), which the author ascribes to adding rain to sunny
  days that never occur. For realistic composed days, cycling trips in a rainstorm (15 m/s wind,
  1.5 mm/h) fall to 0.42 from 1.08 on a mean day, and car trips rise to 1.12 from 0.91.
- **Urban and rural** (chapter 5, Table 5.14). The rain coefficient on bicycle trips is −0.0500
  in rural areas and −0.0385 in urban ones; on walking trips it is +0.0212 rural and −0.0163
  urban.

## What it does not establish

- **That travellers decide on the whole day's weather.** The thesis says so itself (section
  7.3.2): rain is local and brief, station data often misclassify a trip as wet or dry, and the
  day-based methods may fit better because they blur that matching error rather than because
  people use daily weather.
- **That the choice of method matters for prediction.** Hit rates on the 2018 wave differ by at
  most 0.0028 and weighted daily is below seven of the other eight methods. That is a reading of the
  table, an inference.
- **Which rain coefficients are significant.** Chapter 4 marks significance by bold, which the
  extracted text does not keep, and gives no standard errors.
- **How far rain moves departures.** Weather is attached at departure but departure time is not
  an outcome; the choice is of mode only.
- **Mode shares.** Chapter 5 gives percentage changes in trip counts, not shares, and chapter 4
  gives coefficients only.
- **Seasons other than autumn.** The diaries are kept in September to November only.

## What else it holds, unread

Chapter 2 is a literature review of weather and travel behaviour, chapter 6 a latent-class model
of weather sensitivity by modality style (published as Faber et al. 2022), and appendix B the full
estimation results of chapter 4. The discussion compares the results with Sabir 2011, van Stralen
et al. 2015 and Böcker et al. 2013, which this corpus does not hold, and with Creemers, Wets &
Cools 2015, which it holds as
[Creemers, Wets & Cools 2015](creemers-wets-cools-2015-weather-travel-behaviour-netherlands.md).
None were read for this entry.

## Defects

- **The choice count does not fit the null log-likelihood.** Table 4.4 gives N 9,303 and a null
  log-likelihood of −78,250. With at most four alternatives a null log-likelihood can be no
  larger in size than N × ln 4, about 12,900, so −78,250 implies roughly 56,000 choices or more.
  The Ben-Akiva and Swait test (equation 4.3) uses 9,303. That is an inference.
- **The Ben-Akiva and Swait p-value is misread.** The text takes it as the probability that the
  worse model is the true one; the test gives an upper bound on the probability that the worse
  model fits better by chance. Recomputed from equation 4.3's own inputs the value is about 0.283,
  not 0.289. That is an inference.
- **A hit-rate difference is overstated.** The text says the worst model scores 0.02 below the
  best; Table 4.6 gives 0.5691 against 0.5719, a difference of 0.0028.
- **The best-model marginal effects contradict the linear ones** for rain on cycling (+2.69%
  against −4.27%), and the author keeps them while doubting them.
- **The text calls Table 5.14's four weather variables "the four temperature variables".**

## Access constraints

Open in the TU Delft repository. The record allows personal use only and no download or
redistribution without the author's consent unless a Creative Commons licence is shown; no such
licence was seen.

## Currency

Netherlands Mobility Panel, autumn 2013–2017, with 2018 as a test set. Thesis of August 2019.
