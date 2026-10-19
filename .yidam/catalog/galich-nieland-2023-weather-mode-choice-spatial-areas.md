---
name: Galich & Nieland 2023 — The impact of weather conditions on mode choice in different spatial areas
description: "533,563 trips from Mobility in Germany 2017, linked to station and radar weather, with one multinomial logit per RegioStaR7 spatial area type (walk, bicycle, public transport against car driver). Daily precipitation lowers cycling in five of seven area types, but every coefficient prints as 0.00 or −0.01, so its size cannot be recovered. The effect is not significant in metropolises. Heavy rain lowers cycling only in metropolises and in cities of urban regions, and raises it in four other area types. Weather is not interacted with age, sex or purpose. The precipitation unit is probably mislabelled. Read in full, published version."
type: paper
obtained: true
retrieved: 2026-10-19
ttl_days: 365
location:
  - kind: identifier
    value: doi:10.3390/futuretransp3030056
    description: Future Transportation 3 (2023) 1007–1028, open access under CC BY 4.0
  - kind: url
    value: https://elib.dlr.de/197326/1/futuretransp-03-00056.pdf
    description: DLR elib copy of the published PDF (read); the MDPI PDF link refused the request
---

# Galich & Nieland 2023

## What it is

Anton Galich and Simon Nieland (DLR Institute of Transport Research), "The Impact of Weather
Conditions on Mode Choice in Different Spatial Areas", *Future Transportation* 3 (2023),
1007–1028. It is a peer-reviewed journal article.

The trip data are Mobility in Germany (MiD) 2017. Each trip is assigned to one of the seven
RegioStaR7 spatial area types and gets the weather at its departure point. One multinomial
logit is fitted per area type, with walking, bicycle and public transport against car driver.

## What was read

The published PDF, 22 pages, 3,534,150 bytes, sha256 6df34936…9866, in full. That covers
sections 1–4, Tables 1–5, Appendix Tables A1–A5 and the references. Tables 2, 3, 5 and A1–A4,
Figure 3 and Figure 5 were rendered and read as images, because the extracted text was
garbled.

## What it establishes

- **Data** (section 2.1).
  - MiD 2017 is a national diary survey of about 316,000 people in 156,000 households, with
    diary days from May 2016 to September 2017.
  - Trips without a departure grid cell were dropped. Trips up to 5 km could use their arrival
    cell instead. That left 533,563 trips by 214,558 people.
  - The weights were re-fitted by iterative proportional fitting to the original margins.
  - For the models, car-passenger trips (93,874) and trips over 50 km (22,704) were removed
    (section 2.4).
- **Spatial areas** (section 2.2, Table 1). Each trip is assigned the RegioStaR7 type of its
  departure point. Weighted mode shares:

  | Area type | Trips | Walk | Bicycle | Car passenger | Car driver | Public transport |
  |---|---|---|---|---|---|---|
  | Metropolis (urban) | 98,676 | 26% | 14% | 10% | 24% | 26% |
  | Central city (urban) | 84,390 | 24% | 14% | 14% | 33% | 15% |
  | City (urban) | 141,081 | 22% | 11% | 17% | 42% | 8% |
  | Small city/village (urban) | 32,448 | 22% | 10% | 16% | 46% | 6% |
  | Central city (rural) | 30,803 | 22% | 13% | 16% | 41% | 8% |
  | City (rural) | 75,329 | 22% | 10% | 17% | 46% | 5% |
  | Small city/village (rural) | 70,836 | 21% | 9% | 17% | 48% | 5% |

- **Weather** (section 2.3, Table 2).
  - Temperature and wind come from the nearest German Weather Service station, up to 15.55 km
    away.
  - Precipitation comes from the radar-based grid. It is the sum in the hour of departure, or
    the sum over the day.
  - "Heavy rain" is a dummy for at least 15 mm in the hour, or, at daily resolution, the share
    of the day's hours with at least 15 mm (0–83%).
  - The reported models use daily weather. Hourly specifications fitted about equally well
    (McFadden pseudo-R² 0.36–0.44 throughout). The authors chose the daily specification on
    the theory that people choose their mode for the whole day (section 3).
- **Controls** (Table 4). Sex, age group, economic status, education, occupation, car
  availability, weekend, trip purpose, trip length and season. All enter as main effects only.
- **Precipitation on cycling against car** (Table 5, identical to Tables A1–A4; daily sum;
  \* is p<0.05):

  | Area type | Precipitation | Heavy rain (share of hours) |
  |---|---|---|
  | Metropolis (urban) | 0.00 | −0.02\* |
  | Central city (urban) | −0.01\* | 0.03\* |
  | City (urban) | 0.00\* (positive) | −0.08\* |
  | Small city/village (urban) | −0.01\* | 0.08\* |
  | Central city (rural) | −0.00\* | 0.00 |
  | City (rural) | −0.01\* | 0.07\* |
  | Small city/village (rural) | −0.01\* | 0.04\* |

  The text (pp. 1018–1020) agrees with these signs:
  - Precipitation lowers cycling "in almost all spatial area types".
  - It is positive and not significant in metropolises, and positive and significant in
    cities (urban). Both are "very small, indicating negligible effects".
  - Heavy rain lowers cycling only in metropolises and cities (urban). Elsewhere it is
    "positive", which the authors cannot explain beyond a possible interaction with summer.
- **Walking and public transport.** Precipitation coefficients for walking and public
  transport are 0.00 or ±0.01 in every area type. The authors say the weather effects on
  walking are "in most cases lower and less often significant" than on cycling. The heavy-rain
  coefficients for walking, though, point in "different directions" with no straightforward
  reading (p. 1020).
- **Their conclusions** (section 4).
  - Season matters more than daily weather. The authors read this as people adjusting to
    expected weather over weeks, not to the day's weather.
  - "Precipitation and wind speed do not seem to deter cyclists in metropolises as much as in
    more peripheral and rural spatial areas." Table A5 is offered as evidence that this is not
    an artefact of shorter cycling trips: mean bicycle trip length is 4.0 km in metropolises
    against 4.1–5.4 km elsewhere.
- **Descriptive split** (section 3.1, Figure 4 caption and text). Days are put in rain bands
  of <1, 1–15 and ≥15 "mm". Only in central cities (urban) do rain and wind visibly lower the
  cycling share.

## What it does not establish

- **Traveller segments.** Weather is not interacted with age, sex, income, car availability
  or purpose. The only split is by spatial area of departure. The authors tried interactions
  of heat with purpose and day of week and found none distinct (p. 1020). Those were not for
  rain.
- **The size of the rain effect.** The coefficients are printed to two decimals, with no
  standard errors. Every precipitation coefficient therefore reads 0.00, −0.00 or ±0.01. A
  comparison of size across area types cannot be read from the paper.
- **Shares or elasticities.** No change in mode share per unit of rain is reported.
- **Waiting, distance and chaining.** Public transport is one alternative. Trip length is a
  control, not an outcome.

## What else it holds, unread

The references were read as a list only. Those not read include Liu, Susilo & Karlström 2015
in *Transport Policy* 41 (Swedish seasons and regions), Böcker, Dijst & Faber 2016 (Rotterdam),
Tao et al. 2016 and 2018 (Brisbane bus ridership) and Arana et al. 2014 (Gipuzkoa smartcards).

## Defects

- **Table 5 is mislabelled.** It is captioned "Marginal effects". The text calls the values
  β coefficients, and they equal the coefficients in Tables A1–A4.
- **The precipitation unit is probably 0.1 mm, not mm.** This is an inference, not the
  authors'. Table 2 gives hourly precipitation up to 682 mm and daily precipitation up to
  1,771 mm. Table 3 gives seasonal means of 12–26 mm a day. Those values are implausible for
  Germany in millimetres but fit tenths of a millimetre, the unit in the Figure 3 legend. If
  so, the "heavy rain" threshold is 1.5 mm in the hour, not 15 mm.
- **Two-decimal rounding** hides the precipitation coefficients. Some print as "−0.00\*",
  which is significant but has no recoverable size.
- **The abstract outruns the tables.** The abstract says precipitation does not affect
  metropolitan cyclists as much as rural ones. In the tables, though, heavy rain is negative
  and significant for cycling in metropolises and positive in the three rural types where it
  is significant. The claim holds for the precipitation sum only. This is an inference.
- **Inline citation without a number.** "Schmöller et al. 2015" (p. 1007) does not appear in
  the reference list.

## Access constraints

Open access under CC BY 4.0. The MDPI PDF URL returned Access Denied, so the DLR elib copy of
the published PDF was used. The MiD trip data are available on request from the Clearingstelle
Verkehr. The weather data are open (DWD).

## Currency

The survey covers May 2016 to September 2017. Germany's cycling shares, the Deutschlandticket
(2023) and its transit offer have changed since. The Deutschlandticket is outside knowledge,
unchecked against a source.
