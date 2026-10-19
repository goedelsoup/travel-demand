---
name: Faber et al. 2022 — Inferring modality styles by revealing mode choice heterogeneity in response to weather conditions
description: "Transportation Research Part A 162, 282–295, open access. A three-class latent class mode choice model on 46,259 home-based trips by 6,715 Netherlands Mobility Panel members, autumn 2013–2017, with weather from the nearest of 50 KNMI stations. The multimodal class is the most weather-sensitive: in a rainstorm scenario its predicted bicycle probability for a median commute falls from 0.41 to 0.04, against 0.87 to 0.63 for the bike-and-car class and 0.22 to 0.08 for the car-mostly class. Car and licence owners are more likely to be car-mostly, the least sensitive class. Sex does not predict class. Table 9's class labels contradict the text and other tables, so the class-specific rain coefficients cannot be assigned with certainty. Read in full from the TU Delft repository copy of the published article."
type: paper
obtained: true
retrieved: 2026-10-19
ttl_days: 365
location:
  - kind: identifier
    value: doi:10.1016/j.tra.2022.06.003
    description: Faber, Jonkeren, de Haas, Molin & Kroesen 2022, Transportation Research Part A 162, 282–295
  - kind: url
    value: https://repository.tudelft.nl/file/File_cad6cc29-b6e2-481a-9ff4-d31bf4758896
    description: TU Delft repository PDF of the published article (read)
  - kind: url
    value: http://resolver.tudelft.nl/uuid:0c338272-e9c3-41eb-8a18-d009b5526602
    description: TU Delft repository record
---

# Faber et al. 2022

## What it is

R.M. Faber, O. Jonkeren, M.C. de Haas, E.J.E. Molin and M. Kroesen, "Inferring modality styles
by revealing mode choice heterogeneity in response to weather conditions", *Transportation
Research Part A* 162, 282–295, 2022. Peer-reviewed, licensed CC BY. The authors are at TU Delft
and the Netherlands Institute for Transport Policy Analysis (KiM).

It asks whether travellers with a more multimodal modality style respond more to the weather.

## What was read

The published article PDF from the TU Delft repository, 15 pages plus a repository cover,
936,225 bytes, sha256 61d8982b…4fd2. Read in full, references included, from extracted text.

## What it establishes

- **Data** (sections 3.1–3.2, Tables 1 and 4).
  - Netherlands Mobility Panel waves 1–5, 2013–2017: three-day online diaries collected
    September to November, from household members aged 12 or over. 6,715 respondents who
    answered the attitude questions in wave 2 or 4.
  - Sample: 54% female; 47% aged 12–39, 36% 40–59 and 17% 60 or over; 68% own a car, 81% hold a
    driving licence and 12% own an e-bike.
  - Only trips leaving home are used, 46,259 in all, on the ground that the mode chosen there
    is usually kept until return.
  - Weather is 10-minute KNMI data from the station nearest the origin postcode, within 30 km,
    averaged over the day weighted by the hour's trip count, and standardised. Mean rain
    intensity is 0.092 mm/h, maximum 1.96. There is no snow in the sample.
- **Model** (section 3.3). A three-class latent class logit. Only the mode constants and the
  weather parameters vary by class. Class membership depends on sex, age, employment,
  education, urban density, car, licence and e-bike ownership and four mode attitudes. Car is
  the reference mode. Weather improves fit both in sample and out of sample (Table 5).
- **Classes** (Tables 7–8 and section 4). Class 1 "bike + car" (45%), class 2 "car mostly"
  (39%) and class 3 "multimodal" (16%).
- **Who is in which class** (Table 8, against class 1).
  - Car ownership (+0.96) and a driving licence (+1.76) raise membership of the car-mostly
    class (p<0.001). Neither is significant for the multimodal class.
  - Age raises membership of both the car-mostly (+0.13) and the multimodal class (+0.17),
    p<0.001. How age is coded in this function is not stated.
  - Sex is not significant for either class (−0.09, −0.06).
  - E-bike ownership lowers car-mostly membership (−0.41, p<0.01).
- **Rain by class** (Table 11). Predicted probabilities for a median commute under mean weather
  and under a "rainstorm" scenario of 10 °C, 15 m/s wind, 1.5 mm/h rain and 25 W/m² sun:

  | Class | Bicycle, mean → rainstorm | Car, mean → rainstorm |
  |---|---|---|
  | Bike + car | 0.87 → 0.63 | 0.11 → 0.35 |
  | Car mostly | 0.22 → 0.08 | 0.75 → 0.89 |
  | Multimodal | 0.41 → 0.04 | 0.26 → 0.66 |

  In a "wind, rain" scenario of 7 m/s and 1 mm/h, multimodal cycling falls to 0.19 and bike +
  car cycling to 0.76. Multimodal public transport rises from 0.19 to 0.26 in the rainstorm.
- **Authors' reading** (section 4 and conclusions). The multimodal class is the most sensitive
  to weather and the car-mostly class the least. Pooled over classes, the elasticity of bicycle
  share with respect to rain is −0.018 (Table 10).

## What it does not establish

- **Rain alone.** The scenarios move rain together with wind, temperature and sun, so the
  rainstorm changes are not a rain effect. This is an inference.
- **Which rain coefficients belong to which class.** See Defects.
- **Rain sensitivity by person traits directly.** Traits enter only through class membership.
  That car owners are more often car-mostly, and the car-mostly class is least sensitive, links
  car availability to lower sensitivity only through the classes. This is an inference.
- **Income.** It is not in the model.
- **Experience or e-bikes as causes.** The authors say experienced cyclists and e-bike owners
  are less susceptible, and themselves warn the causality may run the other way. No cycling
  experience variable is estimated.
- **Trip-making.** Only mode choice on home-based trips that were made is modelled.

## What else it holds, unread

It cites Nordbakke & Olsen 2019 on weather tolerance in Norway, Motoaki & Daziano 2015 on a
latent-class model of weather and cycling, Hyland et al. 2018 on Chicago commuters, Liu,
Susilo & Karlström 2015 on Sweden, and Helbich, Böcker & Dijst 2014. It also cites Heinen et
al. 2011, Tao et al. 2018 and Miao et al. 2019 (a journal version of a draft this corpus holds).
None were read for this entry.

## Defects

- **Table 9's class labels contradict the rest of the paper.** It labels class 1
  "Multimodal", class 2 "Bike + Car" and class 3 "Car mostly". The text and Table 11
  give class 1 bike + car, class 2 car mostly and class 3 multimodal. So the class-specific rain
  coefficients cannot be read with certainty. Under Table 9's own labels, rain on bicycle
  against car is −0.134 (p<0.001) multimodal, −0.073 (n.s.) bike + car and −0.142 (p<0.05) car
  mostly, and rain on public transport is +0.157 (p<0.01) multimodal.
- **Age coding unstated** in the class-membership function.
- **The car travel-time elasticities** have the wrong sign for the active modes, which the
  authors attribute to correlated travel times.
- **Autumn only**, a mild climate and mean rain under 0.1 mm/h.

## Access constraints

Open access under CC BY. Read from the TU Delft repository copy; the ScienceDirect download
returned an HTML page.

## Currency

September–November 2013–2017, the Netherlands.
