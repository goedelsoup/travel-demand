---
name: Tao, Corcoran, Rowe & Hickman 2018 — Modelling the effect of local weather conditions on bus ridership
description: "Hourly Brisbane bus ridership from Translink smart-card data (4 February to 28 April 2013), set against hourly weather interpolated from 14 Bureau of Meteorology stations, in one SARIMAX model per weather variable. System-wide, rainfall has no significant weekday effect (−41 per mm, p=0.691) and lowers weekend hourly ridership by 83 per mm (p<0.001), with a lagged −24 (p=0.012). Four destination models and over 100,000 stop models show rain effects of both signs. Waiting time is not measured. Read in full, published version, CC BY."
type: paper
obtained: true
retrieved: 2026-10-19
ttl_days: 365
location:
  - kind: identifier
    value: doi:10.1016/j.trc.2017.11.005
    description: Transportation Research Part C 86 (2018) 147–167, open access under CC BY 4.0
  - kind: url
    value: https://livrepository.liverpool.ac.uk/3017227/1/1-s2.0-S0968090X1730311X-main.pdf
    description: University of Liverpool repository copy of the published PDF (read); the ScienceDirect PDF link returned an HTML page
---

# Tao, Corcoran, Rowe & Hickman 2018

## What it is

Sui Tao, Jonathan Corcoran, Francisco Rowe and Mark Hickman, "To travel or not to travel:
'Weather' is the question. Modelling the effect of local weather conditions on bus ridership",
*Transportation Research Part C* 86 (2018), 147–167. It is a peer-reviewed journal article.

It models hourly bus ridership in Brisbane against hourly weather with ARIMAX and SARIMAX
time-series regressions. Weekdays and weekends are modelled separately. There are three spatial
scales: the whole system, four destinations, and individual stops.

## What was read

The published PDF, 21 pages, 1,867,653 bytes, sha256 f0b8b8df…91eb, read in full, references
included. Table 3 and Figures 8 and 10 were rendered and read as images. The other tables were
read from the extracted text, which was clean.

## What it establishes

- **Context** (section 2.1).
  - Brisbane has about one million people in its local government area. About 85% of daily
    trips are by car, 8% by public transport and 7% by active modes (BITRE 2014a, as cited).
  - The bus network has over 400 routes, including an exclusive busway with sheltered
    stations.
  - The climate is subtropical. The summer is hot and wet, with over 130 mm of rain a month.
- **Data** (section 2.2).
  - Translink smart-card transactions from 4 February to 28 April 2013, with boarding and
    alighting stop and time.
  - Bureau of Meteorology readings every 30 minutes from 14 stations: temperature, rainfall,
    relative humidity and wind. Apparent temperature is derived from them.
  - Weather is interpolated to each stop by Empirical Bayesian Kriging.
  - Rainfall stayed below 1 mm in most hours, with a wet spell from mid-February to early
    March.
- **Model** (sections 3.1 and 4.1).
  - Ridership and each weather variable are differenced at 24 hours for weekdays and at 48 hours
    for weekends. On the weekend-only series, 48 hours is one week.
  - One SARIMAX model is fitted per weather variable, concurrent and lagged one hour, to avoid
    collinearity. Each model also has public- and school-holiday dummies.
  - A coefficient is the change in hourly ridership per unit of weather, here per 1 mm of rain.
- **System-wide rain** (Table 3).

  | Period | Rainfall (per mm) | Lagged rainfall (per mm) |
  |---|---|---|
  | Weekday | −41 (p=0.691) | −19 (p=0.868) |
  | Weekend | −83 (p<0.001) | −24 (p=0.012) |

  No weather variable is significant on weekdays. On weekends, temperature (+54 per °C), lagged
  wind (+53 per m/s) and apparent temperature (+43) raise ridership, and humidity (−9 per %)
  lowers it. The authors read this as weekday trips being routine and weekend trips
  discretionary (sections 4.1 and 5).
- **Fit.** Adding weather barely improves on the holiday-only model. Weekend MSE falls from
  62,652 to 57,113 with rainfall, the largest drop of any variable. Weekday MSE does not change
  (Table 3).
- **Destinations** (section 3.2, Tables 1, 5 and 6). The counts are passengers alighting there
  without a further transfer. Rain coefficients, per mm:

  | Destination | Weekday rain | Weekday lagged | Weekend rain | Weekend lagged |
  |---|---|---|---|---|
  | CBD (44 stops) | −9 (p=0.804) | −10 (p=0.801) | −21 (p<0.001) | −7 (p=0.284) |
  | University of Queensland (11) | +18 (p=0.036) | +1 (p=0.911) | −1 (p=0.39) | +1 (p=0.236) |
  | Garden City, on the busway (15) | +2 (p=0.396) | −3 (p=0.248) | −2 (p=0.063) | +1 (p=0.427) |
  | Indooroopilly, on-road stops (13) | +5 (p=0.012) | −5 (p=0.007) | −1 (p=0.316) | −2 (p=0.023) |

  - The authors read the positive weekday rain effects as students switching from walking,
    cycling or car to the bus, and Indooroopilly shoppers stopping for shelter (section 4.2).
  - They attribute Garden City's insensitivity to the busway's shelters, and Indooroopilly's
    sensitivity to its on-road stops (sections 3.2 and 5).
- **Stops** (section 4.3, Figures 8–11).
  - Stops are clustered into 5 weekday and 7 weekend groups. Each group's univariate model is
    applied to its stops' boardings, giving over 100,000 models. Only significant stops are
    mapped.
  - Rainfall is significant at 269 stops on weekdays (Fig. 8b), the fewest of any variable.
    It is significant at 507 stops on weekends (Fig. 10b).
  - Rain coefficients take both signs at both times. The weekday range is −3.91 to +3.45 per mm.
    The weekend range is −2.06 to +1.06.
  - The authors report weekday rain raising boardings around the CBD, the shopping centres and
    the university, and weekend rain lowering them along the busway corridor.
- **Mechanism** (sections 1, 2.1 and 5). Exposure while walking to and waiting at stops is
  named as the reason buses are weather-sensitive, citing Hofmann & O'Mahony 2005. It is
  argued, not measured.

## What it does not establish

- **Waiting.** No waiting time, waiting disutility or stop-level exposure is measured. The
  shelter explanation compares two shopping centres and is not tested.
- **Mode shift.** Only bus smart cards are used. Rail, ferry, car and active trips are not
  observed, so shift and trip cancellation cannot be told apart. The authors list this as
  future work.
- **A rain effect net of other weather.** Each weather variable is in its own model, so the
  rain coefficient also carries whatever weather moves with rain.
- **Traveller segments.** There is no person data. Students and workers are named only to
  explain destination results.
- **A share or elasticity.** The coefficients are in riders per hour per mm. No baseline is
  given for turning them into percentages.
- **Season.** Three months of one wet season.

## What else it holds, unread

The paper cites Tao et al. 2016 (*J. Transp. Geogr.* 54) on Brisbane bus use by weather, and
Kashfi, Lee & Bunker 2013 (ATRF) on rain and daily Brisbane bus ridership. It also cites Guo
et al. 2007 on Chicago, Singhal et al. 2014 on New York, Arana et al. 2014 on Gipuzkoa and
Trépanier et al. 2012 on Canadian cities, and the reviews by Böcker, Dijst & Prillwitz 2013
and Koetse & Rietveld 2009. None of these were read.

## Defects

- **Stars do not match the legend.** Table 3's legend gives \*\*\* as p<.001, but 0.003 and
  0.007 carry \*\*\*. Tables 5 and 6 do the same for 0.005, 0.007 and 0.01.
- **Typo in Table 3.** Model 21's AIC is printed as "7333, 818".
- **Overstated weekend rain at Garden City.** Section 4.2 says rain and lagged rain had
  "significant negative effects" at both shopping centres on weekends. Garden City's rain is
  p=0.063 and its lagged rain is positive and not significant. At Indooroopilly only lagged
  rain is significant.
- **The stop maps are not corrected for multiple testing.** This is an inference. Each stop is
  tested once per variable: 5,970 weekday stops and 4,496 weekend stops (Table 2). At the 5%
  level, chance alone would mark about 300 weekday and 225 weekend stops. The 269 weekday rain
  stops are below that, so the weekday rain map may be mostly noise. The 507 weekend stops are
  about twice it.
- **The shelter argument conflicts with the stop maps.** This is an inference. Garden City's
  weekday insensitivity is attributed to busway shelters. Yet the weekend stop maps show rain
  lowering boardings along the busway. Shelter alone does not explain both.
- **Unclear unit for the system-wide series.** The destination series count journeys ending
  there, and the stop series count boardings. The text does not say which the system-wide
  hourly series counts.
- **A legend bin spans zero.** Fig. 10b has a "−0.03 ~ 0.2" class, so the map's colours do not
  separate positive from negative effects there.

## Access constraints

Open access under CC BY 4.0, as the first page states. The smart-card data came from Translink
and are not public. The weather data come from the Bureau of Meteorology.

## Currency

The data cover February to April 2013, one wet season in one city. Changes to Brisbane's
network and fares since then are outside this source.
