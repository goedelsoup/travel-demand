---
name: "Creemers, Wets & Cools 2015 — Meteorological variation in daily travel behaviour: evidence from revealed preference data from the Netherlands"
description: "Theoretical and Applied Climatology, 2015; the author's manuscript is open on ORBi (Liège). 120,770 trips from the Dutch national travel survey MON2008 matched to hourly weather from the nearest of 36 KNMI stations at the trip's origin municipality. Multinomial logit models estimated by generalised estimating equations for mode (car, public transport, non-motorised, other) and for trip purpose. In the mode model, each hour of rain so far that day lowers the odds of a non-motorised mode against the car by about 4% (−0.0038 per 0.1 h, SE 0.0006); rain had no significant effect on public transport against the car, and the rain amount and duration in the hour of the trip were not retained. The first rain in seven days goes with higher odds of non-motorised travel, which the paper does not discuss. In the purpose model, rain in the hour of departure lowers the odds of a leisure trip against a commute. Only coefficients are reported, with variables kept by significance. Read in full from the author's manuscript."
type: paper
obtained: true
retrieved: 2026-10-20
ttl_days: 365
location:
  - kind: identifier
    value: doi:10.1007/s00704-014-1169-0
    description: Creemers, Wets & Cools 2015, Theoretical and Applied Climatology
  - kind: url
    value: https://orbi.uliege.be/bitstream/2268/166625/1/CWC_V4_201404181924.pdf
    description: Author's manuscript on ORBi, University of Liège (read)
  - kind: url
    value: https://orbi.uliege.be/handle/2268/166625
    description: ORBi record
  - kind: url
    value: http://hdl.handle.net/1942/18810
    description: Hasselt University record, closed to outside users on 2026-10-20
---

# Creemers, Wets & Cools 2015

## What it is

Lieve Creemers and Geert Wets (Transportation Research Institute, Hasselt University) and Mario
Cools (LEMA, Université de Liège), "Meteorological variation in daily travel behaviour: evidence
from revealed preference data from the Netherlands", *Theoretical and Applied Climatology*,
2015. The volume and pages, 120(1–2), 183–194, come from a search result and were not checked
for this entry.

It asks how hourly and daily weather relate to the purpose and the mode of trips recorded in a
national travel diary.

## What was read

The author's manuscript on ORBi, 15 pages, 645,393 bytes, sha256 e116ccc5…d866. Read in full,
appendix and references included, from extracted text. Its acknowledgements thank the editor
and reviewer, so it is a version after review. OpenAlex labels it a submitted version. The
published version was not read.

## What it establishes

- **Data** (section 2.1, Table 1). The Dutch national travel survey of 2008, MON2008: 18,102
  households, response rate 70.3%, 120,770 trips. Trips are weighted to population
  statistics. Modes are grouped as car (driver or passenger) 47.93%, public transport (train,
  bus, tram, metro) 4.70%, non-motorised (cycling, moped and walking) 45.86% and other 1.51%.
  Purposes are commuting (work or school) 27.53%, shopping, leisure, visits and other.
- **Weather** (section 2.2, Table 3). Hourly data from 36 Royal Netherlands Meteorological
  Institute stations. Each municipality takes its nearest station, or the second nearest when
  data are missing, and each trip takes the weather of its origin municipality. Precipitation
  enters as the amount (0.1 mm) and duration (0.1 h) in the hour of the trip, the amount and
  duration so far that day, and whether it is the first precipitation in seven days. Mean
  daily precipitation duration up to the trip hour is 10.60 tenths of an hour (SD 20.35).
- **Model** (section 3, Appendix A). Two multinomial logit models estimated by generalised
  estimating equations, which allow a person's trips to be correlated. The mode model has car
  as reference and controls for age, sex, education, occupation, income, licence, household
  size, urbanisation, trip purpose, distance and peak hour. One thermal index, physiologically
  equivalent temperature, stands for temperature, humidity and wind. Only variables significant
  at 5% are kept.
- **Rain and mode** (section 4.2, Tables 6 and 7). Against the car:

  | Variable | Public transport | Non-motorised | Other |
  |---|---|---|---|
  | Rain duration so far that day, per 0.1 h | 0.0012 (0.0014) | −0.0038 (0.0006) | −0.0016 (0.0027) |
  | First rain in seven days | 0.2447 (0.2406) | 0.4554 (0.1189) | 0.1591 (0.3866) |

  Hourly rain amount, hourly rain duration and daily rain amount were not retained in the mode
  model. The authors read the daily duration term as non-motorised modes being used more in
  good weather because they are unsheltered.
- **Other weather and mode** (section 4.2). Sunshine in the trip hour raises the odds of
  non-motorised modes (0.0060 per 0.1 h). The first thunderstorm in 30 days lowers them
  (−0.4217). Each unit of physiologically equivalent temperature lowers the odds of public
  transport (−0.0094) and raises those of non-motorised modes (0.0092). Snow, ice, cloud and
  fog were not retained.
- **Rain and purpose** (section 4.1, Table 5). Against commuting, rain amount in the hour of
  departure lowers the odds of a leisure trip (−0.0067 per 0.1 mm, SE 0.0027) and raises those
  of a visit (0.0054, SE 0.0023). The first rain in seven days lowers the odds of shopping
  (−0.3426) and visit trips (−0.5467). Rain duration so far that day raises the odds of leisure
  and visit trips.

## What it does not establish

- **Shares or marginal effects.** Only coefficients against the car are given. Each hour of
  rain so far that day lowers the odds of a non-motorised mode against the car by about 4%
  (exp(−0.038)); a day with five hours of rain before the trip, by about 17%. These are
  calculations from the coefficient and are an inference.
- **An effect of rain in the hour of the trip on mode.** The hourly terms were dropped because
  they were not significant at 5%. That is a failure to detect, not an estimate of zero, and
  the daily duration term is correlated with them. That is an inference.
- **Cycling apart from walking.** Non-motorised modes pool cycling, moped and walking.
- **How many trips rain removes.** The purpose model compares purposes among trips made. Fewer
  leisure trips relative to commutes in rain may be leisure trips lost or commutes kept. That
  is an inference.
- **Rain where the trip went.** Weather is from the station nearest the origin municipality.
  The authors warn that station data applied to wide areas and hourly data both add error.

## What else it holds, unread

It cites Khattak & de Palma 1997 on Brussels commuters, Thomas, Jaarsma & Tutert 2013 on Dutch
cycle-path counts, Sabir et al. 2011 on rain and commuting speed in the 1996 Dutch survey,
Böcker, Prillwitz & Dijst 2013 on 2050 climate and Randstad mode choice, Cools & Creemers 2013
on weather forecasts, and Van Berkum et al. 2006 on Dutch urban travel demand. It also cites
Cools et al. 2010 and Heinen, Maat & van Wee 2011, which this corpus holds. None were read for
this entry.

## Defects

- **The first rain in seven days goes the unexpected way, unremarked.** It raises the odds of
  a non-motorised mode against the car (0.4554, SE 0.1189), while the text reads the rain terms
  as good weather favouring those modes. The variable is true for 1.35% of trips.
- **One percentage is miscomputed.** The text gives a 33.40% fall in the odds of non-motorised
  modes for the first thunderstorm in 30 days; exp(−0.4217) − 1 is −34.4%.
- **The temperature unit is stated two ways.** Section 4.1 reads the PET coefficient per °C;
  section 4.2 reads the same kind of coefficient per 0.1 °C. Table 3 gives PET with a mean of
  7.52, so degrees are the likely unit. That is an inference.
- **A wrong table reference.** The rarity of snow is said to be evidenced by Table 1, which
  holds trip shares; the snow frequencies are in Tables 2 and 3.
- **Significance is shown by italics,** which the extracted text does not keep. Significance
  above was judged from the coefficient and its standard error.
- **No fit statistic is reported** although the appendix describes the QIC for model
  selection.
- **The regression assumptions are misstated.** Section 2.2 says regression assumes the
  predictors are uncorrelated.

## Access constraints

The author's manuscript is open on ORBi, whose record marks it open access. The Hasselt copy was
closed to outside users when tried on 2026-10-20. The published version is behind Springer's
paywall and was not read.

## Currency

Dutch national travel survey, 2008. Published 2015.
