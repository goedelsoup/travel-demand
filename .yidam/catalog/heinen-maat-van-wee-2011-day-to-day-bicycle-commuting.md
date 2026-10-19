---
name: Heinen, Maat & van Wee 2011 — The day-to-day choice to commute or not commute by bicycle
description: "A year-long panel of 633 Dutch part-time cycle commuters (Delft, Zwolle and two neighbouring municipalities, June 2008 to June 2009), with 8,680 commute days and a GEE logit on cycling to work. Daily rain amount lowers the odds of cycling (−0.002 per 0.1 mm, p<0.01), and rain duration lowers it weakly (p<0.1). Split into occasional and frequent cyclists, the rain coefficients keep the same point estimates but lose significance. Pleasant weather drives occasional cyclists, while wind drives frequent ones. A rain × business-attire interaction was not significant. Read as chapter 5 of Heinen's 2011 TU Delft thesis, which gives the text accepted at TRR. The TRR version is paywalled and not read."
type: paper
obtained: true
retrieved: 2026-10-19
ttl_days: 365
location:
  - kind: identifier
    value: doi:10.3141/2230-02
    description: Transportation Research Record 2230 (2011), the journal version; closed access, not read
  - kind: url
    value: https://books.bk.tudelft.nl/press/catalog/book/105
    description: TU Delft Press record of Heinen's thesis "Bicycle commuting" (Sustainable Urban Areas 43, IOS Press/Delft University Press, 2011, ISBN 978-1-60750-772-7 online); its free PDF download was read
---

# Heinen, Maat & van Wee 2011

## What it is

Eva Heinen, Kees Maat and Bert van Wee, "The day-to-day choice to commute or not commute by
bicycle". It is chapter 5 (pp. 101–121) of Eva Heinen, *Bicycle commuting*, a PhD thesis
defended at TU Delft on 15 June 2011 and published as Sustainable Urban Areas 43.

The chapter header says it was "Accepted at Transportation Research Record". The published
article is TRR 2230 (2011), doi:10.3141/2230-02. That article is closed access with no
repository copy, so it was not read, and any differences from the thesis text are unknown.

## What was read

The thesis PDF, 266 pages, 4,139,571 bytes, sha256 6248ec79…52c5. Read: the title pages and
chapter 5 in full, including its references. Tables 5.1 and 5.2 were also rendered and read
as images. The other chapters were not read.

## What it establishes

- **Sample** (section 5.4.1).
  - Part-time cycle commuters, defined as people who cycle the whole way to work at least
    once a year. They were recruited from an earlier survey of residents of Delft, Zwolle,
    Midden-Delfland and Pijnacker-Nootdorp and of employees of several large companies.
  - Each was emailed on a random weekday about once every two weeks, from June 2008 to June
    2009, and asked how they commuted that day. The bicycle focus was not disclosed to them.
  - 834 people were approached and 12,928 questionnaires came back, a 65% response.
  - Excluding people who moved or changed jobs, and days not worked away from home, left
    8,680 days from 633 people.
- **Commuters** (Table 5.1).
  - Mean one-way distance 6.7 km. 94% own a car. 55% are men, 59% highly educated.
  - Delft 44%, Zwolle 23%, Pijnacker-Nootdorp 18%, Midden-Delfland 15%.
  - Commute days were 50.9% by bicycle and 36.3% by car. It rained on 63% of days, with a
    mean of 2.6 mm a day.
- **Weather** (section 5.4.2). Daily data from KNMI stations, Rotterdam for the Delft area and
  Marknesse for Zwolle. Variables: precipitation amount (0.1 mm) and duration (0.1 h), sunshine,
  temperature, wind, visibility, a rain-day dummy, frost and previous-week temperature.
- **Model** (section 5.4.3). Logistic GEE with exchangeable correlation, outcome cycled to
  work or not. Only variables significant in the full GEE were kept. The results were checked
  with a GEE on people with 10 or more responses and a random-intercept RCA (GLLAMM). Both gave
  similar results.
- **Weather coefficients** (Table 5.2; \* p<0.1, \*\* p<0.05, \*\*\* p<0.01):

  | Variable | GEE all | GEE ≥10 responses | RCA | Occasional | Frequent |
  |---|---|---|---|---|---|
  | Precipitation amount (per 0.1 mm) | −0.002\*\*\* | −0.002\*\*\* | −0.003\*\*\* | −0.002 | −0.002 |
  | Precipitation duration (per 0.1 h) | −0.002\* | −0.002 | −0.003 | −0.007 | −0.002 |
  | Maximum temperature | 0.002\*\*\* | 0.003\*\*\* | 0.004\*\*\* | 0.005\*\*\* | 0.000 |
  | Sunshine (per 0.1 h) | 0.003\*\*\* | 0.002\*\*\* | 0.005\*\*\* | 0.007\*\*\* | 0.003 |
  | Wind, daily mean (per 0.1 m/s) | −0.005\*\*\* | −0.005\*\*\* | −0.008\*\*\* | −0.009 | −0.007\*\* |

  Season, previous-week temperature, frost and visibility were not significant and were
  dropped. The authors conclude that the day's weather explains more than longer-term
  conditions (section 5.5.1).
- **Segments** (section 5.5.2).
  - Occasional cyclists cycle on at most a third of their commute days (232 people). Frequent
    cyclists cycle on at least two thirds (237 people).
  - Occasional cyclists respond to temperature and sunshine, which make cycling pleasant.
    Frequent cyclists respond to wind and to work-location and trip-chaining complications.
  - Rain is not significant in either group alone.
- **Interactions** (section 5.5.1).
  - Only female × darkness is significant (−0.249, p<0.05).
  - Rain × business attire was tested and was not significant: "cycling in the rain wearing
    business attire is no more unpleasant".
  - Gender × distance and attire × distance were not significant either.
- **Other controls** (Table 5.2, all-cases GEE).
  - Women −0.248 (p<0.1). Car ownership −1.277, needing a car at work −1.72, distance −0.085
    per km, and trip chaining −0.365, all p<0.01. Business attire −0.437 (p<0.05).

## What it does not establish

- **Rain by age, gender or income.** Of the person traits, only the frequent/occasional split
  and attire are interacted with rain. Gender, age, education and car ownership enter as main
  effects only, so the rain effect by those segments is not estimated.
- **That the two groups respond differently to rain.** The point estimates are equal (−0.002)
  and neither is significant. The split cannot show a difference in rain sensitivity.
- **A mode-share change.** The coefficients are log-odds per unit of daily weather, for the
  choice to cycle to work. The alternative modes are not modelled separately.
- **Hourly weather.** Weather is the daily total at one station per region, Rotterdam or
  Marknesse, not at the commuter's home. Rain at the commute hour is not measured.
- **Commuters in general.** The sample is self-selected part-time cyclists in cycling-friendly
  Dutch towns. People who never cycle and people who always cycle are outside it.

## What else it holds, unread

The other thesis chapters were not read: the literature overview, the work-related factors,
attitudes and norms, and the Delft–Zwolle comparison. Chapter 5's references cite Sabir et al.
2009 on Dutch national travel data and weather, Nankervis 1999 and Brandenburg et al. 2007.
None of these were read.

## Defects

- **Walking count in Table 5.1.** Walking is 458 days at 1.8%. The other counts plus 458 sum to
  9,031, not the stated n of 8,731. A count of 158 gives 1.8% and the right total, so 458 is
  probably a typo for 158. This is an inference.
- **Two sample sizes.** Table 5.1 states n=8,731. The text states 8,680 cases.
- **Sign of "transporting goods".** Table 5.2 gives +1.465 (p<0.01) in the full model and
  positive values in every column. The abstract and section 5.5.1 say commuters "needing to
  transport goods" are less likely to cycle. Either the sign or the coding is reversed.
- **"Needing a bicycle during office hours"** is "yes" for 95.3% of days in Table 5.1, which
  is implausible. The yes and no rows are probably swapped. This is an inference.
- **Missing constant.** Table 5.2 prints no constant for the first, all-cases GEE column.
- **Significance note for the segment columns.** The text says "only a significance level
  larger than 0.05 is marked", which presumably means smaller than 0.05. The columns still
  carry \*\*\* and \*\* marks.

## Access constraints

The thesis PDF is a free download from TU Delft Press. It is © 2011 Eva Heinen, all rights
reserved, so it can be read and cited but not redistributed. The TRR article is closed access.

## Currency

The data are from 2008–2009, before e-bikes spread widely in the Netherlands. That timing is
outside knowledge, unchecked against a source.
