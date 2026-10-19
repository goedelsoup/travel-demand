---
name: Böcker, Uteng, Liu & Dijst 2019 — Weather and daily mobility in international perspective
description: "Trip-level national travel survey data for Utrecht, Oslo, Stavanger and Stockholm, linked to hourly weather and fitted in one generalised SEM per region. Rain at the hour of travel lowers cycling against car in Utrecht (logit −0.259, p<0.01), where a quarter of trips are cycled. It has no significant direct effect on any mode in the three Scandinavian regions, where cycling is 3–6% of trips, and none on walking or public transport anywhere. Rain lowers outdoor-leisure trips in Oslo and Stavanger. Read in full, published version."
type: paper
obtained: true
retrieved: 2026-10-19
ttl_days: 365
location:
  - kind: identifier
    value: doi:10.1016/j.trd.2019.07.012
    description: Transportation Research Part D 77 (2019) 491–505, open access under CC BY-NC-ND 4.0
  - kind: url
    value: https://hdl.handle.net/11250/2766257
    description: NVA (Sikt) record; the published PDF was obtained through its file link (read)
  - kind: url
    value: https://hdl.handle.net/10852/77079
    description: University of Oslo DUO record, submitted version (not read)
---

# Böcker, Uteng, Liu & Dijst 2019

## What it is

Lars Böcker, Tanu Priya Uteng, Chengxi Liu and Martin Dijst, "Weather and daily mobility in
international perspective: A cross-comparison of Dutch, Norwegian and Swedish city regions",
*Transportation Research Part D* 77 (2019), 491–505. It is a peer-reviewed journal article. One
generalised structural equation model is fitted per region. Weather and controls predict trip
purpose. Purpose predicts trip chaining. Both predict distance. All of them predict mode, as a
multinomial logit with car as the reference.

## What was read

The published PDF, 15 pages, 1,588,143 bytes, sha256 e48f398f…1e53, in full. That covers
sections 1–4, Tables 1–3, Appendix Tables A1–A4 and the references. Fig. 3, the modal split by
temperature, wind and precipitation, and Table A3 were also rendered and read as images.

## What it establishes

- **Data** (section 2.2, Table 1). Survey trips by adults, by walking, cycling, public transport
  or car, with return trips home removed. Each trip is linked to hourly weather at its departure
  time from a station within 20 km of the home. Rain is a dummy for precipitation in that hour
  with the temperature above zero.

  | Region | Survey | Respondents | Trips | Trips in rain | Bicycle | Walk | Public transport | Car |
  |---|---|---|---|---|---|---|---|---|
  | Utrecht | Dutch, 2010–2012 | 4,413 | 8,972 | 20.4% | 26.3% | 19.5% | 4.9% | 49.3% |
  | Oslo | Norwegian, 2013–2014 | 6,454 | 14,601 | 10.1% | 4.5% | 28.9% | 16.4% | 50.3% |
  | Stavanger | Norwegian, 2013–2014 | 1,981 | 5,454 | 17.6% | 6.3% | 21.1% | 4.5% | 68.1% |
  | Stockholm | Swedish, 2011 | 2,087 | 4,650 | 9.4% | 2.7% | 30.2% | 19.0% | 48.0% |

- **Climates** (section 2.1). Utrecht and Stavanger are maritime: 833 mm and 1,180 mm of
  precipitation a year. Oslo and Stockholm are humid continental: 763 mm and 539 mm.
- **Direct effect of rain on mode against car** (Table 3, multinomial logit coefficients):

  | Region | Walk | Cycle | Public transport |
  |---|---|---|---|
  | Utrecht | −0.035 | **−0.259** (p<0.01) | 0.082 |
  | Oslo | −0.083 | 0.005 | 0.077 |
  | Stavanger | 0.075 | −0.099 | 0.152 |
  | Stockholm | −0.147 | −0.339 | 0.174 |

  Only the Utrecht cycling coefficient is significant. The authors say "we cannot statistically
  confirm any wind or precipitation effects on transport mode choice in the three Scandinavian
  cities".
- **Their explanation** (section 3, p. 500, and section 4). Utrecht has more trips in the rain
  and relies far more on the bicycle. In car-dependent Stavanger, "people drive much of their
  trips regardless of weather". Utrecht and Stavanger share a broadly maritime climate but
  respond very differently, which the authors put down to the transport regime.
- **Rain and trip purpose** (Table 3). Rain lowers outdoor-leisure trips relative to work or
  study trips in Oslo (−0.393, p<0.01) and Stavanger (−0.523, p<0.01). It also lowers other
  leisure trips in Stavanger (−0.293, p<0.05). There is no significant effect on chaining or
  distance in any region.
- **Descriptive split** (Fig. 3, read by eye to a few points). In Utrecht the bicycle share is
  about 27% with no precipitation and about 22–23% in rain. The car share is correspondingly
  higher. The Scandinavian bars change little between dry hours and rain.
- **Robustness** (sections 2.2–2.3). Weather on earlier or later trips the same day had no
  effect, so lags were dropped. An hourly precipitation sum fitted worse than the rain dummy.
  Separate logit, Tobit and multinomial logit models gave similar weather effects.

## What it does not establish

- **Total effects.** Table 3 reports direct effects only. The authors note that total effects,
  through chaining and distance, "may still be substantial, even when direct effects are not
  significant". They are not reported.
- **Shares or elasticities.** The coefficients are log-odds against car. The paper does not
  turn them into a change in mode share. Fig. 3 is not adjusted for any controls.
- **Segments.** Weather is not interacted with age, gender, income or trip purpose. The
  authors list differences between groups as future work.
- **Waiting.** Public transport is one mode, so access, egress and waiting time are not
  separated.
- **Intensity.** Rain is a yes/no for the hour. Light and heavy rain are pooled in the models.

## What else it holds, unread

The references were read as a list only. Those not read include Creemers, Wets & Cools 2014
(Dutch revealed-preference data), Cools et al. 2010 (TRR 2157), Sabir 2011 and Liu, Susilo &
Karlström 2015.

## Defects

- **Table A3 is misaligned.** In the typeset Stavanger table (p. 504), the rows for darkness,
  temperature, wind, rain and snow sit two rows below their labels, so the "Rainfall" row shows
  the temperature-squared values. Table 3 prints the same numbers correctly aligned, and Table 3
  is used here. The "owns bicycle" and "# cars" rows on the same page are offset too.
- **Fig. 3 and the models code rain differently.** Fig. 3 has two rain bands, ≤1 mm and >1 mm.
  The models use a single dummy.
- **Small samples for rare weather.** Stockholm has 4,650 trips, of which 9.4% were in rain. Its
  rain coefficient on cycling (−0.339) is larger than Utrecht's but not significant. With only
  2.7% of trips cycled, the test has little power there. This last point is an inference, not
  the authors'.

## Access constraints

Open access under CC BY-NC-ND 4.0. ScienceDirect refused the direct PDF request (403). The NVA
public download endpoint also returned 403, and its file link served the published PDF.

## Currency

The survey data are from 2010–2014. The regions' cycling shares and transit systems have
changed since.
