---
name: Miao, Welch & Sriraj 2016 — Extreme weather effects on ridership and the decision to invest in canopy coverage (draft report)
description: "Draft report, July 2016, for the UIC Urban Transportation Center. Station fixed-effect panels of daily ridership against binary extreme-weather days, with weather interacted with station exposure. Chicago rail, 2012, 105 stations: heavy rain lowers weekday ridership at above-ground stations by 1.4% and weekend by 4.1%; underground stations lose about 2 points less; canopy coverage moderates nothing. Utah bus, 2010–2015, about 7,300 stops: heavy rain lowers ridership at unsheltered stops; a shelter offsets about a fifth of the weekday loss (p<0.1) and none of the weekend loss. Waiting is not measured. Read in full; the 2019 journal article is closed and was not read."
type: report
obtained: true
retrieved: 2026-10-19
ttl_days: 365
location:
  - kind: url
    value: https://uofi.box.com/shared/static/o4z4cs4izraw2a7wtxe7du48iip6ia4g.pdf
    description: Draft report PDF (read), linked from the UIC Urban Transportation Center project page
  - kind: url
    value: https://utc.uic.edu/research/decision-analysis-to-address-extreme-weather-extreme-weather-effects-on-ridership-and-modeling-the-decision-to-invest-in-canopy-coverage/
    description: UIC Urban Transportation Center project page
  - kind: url
    value: https://rosap.ntl.bts.gov/view/dot/31626
    description: US DOT ROSA P record; its PDF returned 403 Access Denied and was not read
  - kind: identifier
    value: doi:10.1016/j.jtrangeo.2018.11.007
    description: Miao, Welch & Sriraj 2019, Journal of Transport Geography 74, 125–133, the journal article built on this report; closed, not read
---

# Miao, Welch & Sriraj 2016

## What it is

Qing Miao and Eric Welch (Arizona State University) and P.S. Sriraj (Urban Transportation
Center, University of Illinois at Chicago), "Decision Analysis to Address Extreme Weather:
Extreme Weather Effects on Ridership and Modeling the Decision to Invest in Canopy Coverage",
Draft Report, July 2016. It is a research-centre report, marked draft, not peer-reviewed.

It has three parts. Part I sets out a decision-tree model for choosing stop coverage. Part II
estimates how extreme weather affects daily ridership, and whether station exposure moderates
it, in two cases: Chicago Transit Authority rail and Utah Transit Authority bus. Part III feeds
the Utah estimates into a cost-benefit and decision analysis of shelters and benches.

The authors later published the work as Miao, Welch & Sriraj 2019, "Extreme weather, public
transport ridership and moderating effect of bus stop shelters", *Journal of Transport
Geography* 74, 125–133. That article is closed and was not read. Its estimates may differ from
this draft's.

## What was read

The draft report PDF, 30 pages, 1,131,816 bytes, sha256 179ef026…ed58, read in full, references
included. The PDF's internal creation date is 2019-02-08. Pages 19 (the Utah data definitions)
and 23 (Table 5) were rendered and read as images, and match the extracted text.

## What it establishes

- **Model** (section 3.3, equation 1).
  - Log daily ridership at station *i* on day *t* is regressed on binary extreme-weather days
    and their interactions with a time-invariant station characteristic. Month fixed effects
    and station fixed effects are included; the Utah models add year fixed effects.
  - Because of the station fixed effects, the characteristic's own effect is not estimated.
    Only its interaction with weather is. The authors argue this handles the endogenous
    placement of amenities.
  - Weekdays and weekends are estimated separately.
- **Chicago rail** (section 3.4, Tables 1–3).
  - 105 stations in 2012, excluding the Loop and the Purple and Brown lines. Weather comes from
    Midway Airport.
  - Heavy rain is a day at or above the 90th percentile of daily precipitation, 0.25 inch.
    About 10% of days qualify.
  - Canopy coverage was measured with a survey wheel and grouped as low (<50%), medium
    (50–80%) and high (>80%). Underground stations count as high.
  - At above-ground stations heavy rain lowers ridership by 0.0137 log points on weekdays and
    by 0.0413 on weekends (both p<0.01). Subway stations lose 0.0201 (weekday) and 0.0247
    (weekend) less (both p<0.01). The authors report the weekday subway total as positive and
    not significant (Table 2).
  - Canopy coverage does not moderate heavy rain on either day type. The interactions are
    0.0016 and 0.0030 on weekdays and 0.0139 and 0.0083 on weekends, none significant (Table 3).
  - Extreme cold lowers weekday ridership by 14% and extreme heat by 11% at above-ground
    stations. Heat raises weekend ridership.
- **Utah bus** (section 3.5, Tables 4–5).
  - About 7,300 stops across seven counties of the Wasatch Front, 2010–2015. About half are in
    Salt Lake County. Weather is the county mean of NOAA GHCN-Daily stations.
  - Ridership is the average boardings per sampled bus run at the stop, because automatic
    passenger counters are on only half the fleet. Days with no sampled run are dropped.
  - 76% of stop-days have a shelter and 79% a bench.
  - Heavy rain is defined as a day at or above the 75th percentile of daily precipitation,
    given as 0.75 inch. 28% of stop-days qualify (Table 4).
  - Rain coefficients (Table 5):

    | Term | Weekdays | Weekends |
    |---|---|---|
    | Heavy rain, unsheltered stops | −0.00567 (p<0.01) | −0.00512 (p<0.01) |
    | Shelter × heavy rain | +0.00120 (p<0.1) | −0.000855 (n.s.) |
    | Heavy rain, stops without a bench | −0.00543 (p<0.01) | −0.00446 (p<0.01) |
    | Bench × heavy rain | +0.000856 (n.s.) | −0.00165 (p<0.1) |

  - Shelter also moderates extreme cold (+0.00336) and heat (+0.00349) on weekdays, p<0.05.
    Benches moderate both on weekdays at p<0.01. Nothing is moderated on weekends.
  - The authors conclude that shelters reduce the ridership loss from heavy precipitation,
    and that the moderating effect is stronger on weekdays than weekends (sections 3.6 and 5).
- **Decision analysis** (Part III, Table 6, Figure 8). At the $1.08 average fare and 26 hot,
  26 cold and 65 rainy days a year, a bench breaks even at about 66–116 daily boardings and a
  shelter at about 850–1,490, depending on the discount rate. At 50 daily boardings a shelter
  has a negative net present value in every scenario. Only ridership saved on extreme-weather
  days is counted as a benefit.
- **Mechanism.** Station exposure is taken as the channel: amenities "reduce passenger
  exposure to weather" (section 5). This is argued from the sign of the interactions, not
  measured.

## What it does not establish

- **Waiting.** No waiting time, perceived wait, waiting disutility or time at the stop is
  measured. The outcome is ridership.
- **Rain intensity or timing.** Weather is a daily binary at the county or airport level.
  Whether it rained while a rider waited is not known.
- **Mode shift or trip suppression.** Only the agency's own boardings are observed.
- **Traveller segments.** There is no person data.
- **Who uses the sheltered stops.** Shelter placement is fixed per stop, so the interaction
  also carries anything else that differs between sheltered and unsheltered stops on rainy
  days, such as route type or trip purpose. This is an inference; the authors treat the
  interaction as exogenous.
- **Canopy effects at Chicago rail.** One year of data and little variation in coverage; the
  authors call it an open question (section 3.6).
- **New riders.** Whether shelters attract riders on ordinary days is not estimated (Part III).

## What else it holds, unread

It cites Guo, Wilson & Rahbee 2007 on Chicago, Singhal, Kamga & Yazici 2014 on New York subway
stations by type, Stover & McCormack 2012 on Pierce County buses, Changnon 1996, Cravo & Cohen
2009, Kalstein et al. 2009 (so spelled in the report) and Law & Taylor 2001 on shelters. None of these were read.

## Defects

- **The Utah heavy-rain threshold cannot be right as printed.** Section 3.5.1 gives the 75th
  percentile of daily precipitation as 0.75 inch, and Table 4 has 28% of stop-days at or above
  it. Figure 7 plots average daily precipitation by month and county at no more than about
  0.14 inch. A 75th percentile of 0.75 inch is not consistent with that. This is an inference;
  the true threshold is not given.
- **The log scale is unclear.** Equation 1 logs ridership, and Part III reads the coefficients
  as percentages. Yet Table 4's outcome has a minimum of 0 and a mean of 0.297, and Table 5's
  constant is +0.212. The log of a mean below 1 would be negative, and log 0 is undefined.
  The report does not say how zeros were handled or whether the Utah outcome was logged. This
  is an inference. If unlogged, −0.00567 is boardings per run, about 2% of the mean.
- **Text and Table 5 disagree on weekend rain.** Section 3.5.2 says weekend ridership is "affected
  more by rainfall at bus stops with shelter", marginally significant. In Table 5 the
  marginally significant weekend rain interaction is the bench one (−0.00165, p<0.1). The
  shelter one is −0.000855 and not significant.
- **Standard errors.** Section 3.3 says they are clustered by station. Tables 2 and 5 say
  "robust".
- **Inverted thresholds and labels.** Extreme cold is defined as "at or above" the 10th
  percentile in both cases (sections 3.4.1 and 3.5.1), and Table 4 labels extreme hot as
  ">= 10th percentile". Table 1 uses "<=" for cold, so the text is the slip.
- **Wrong year in a figure title.** Figure 5 is titled 2014; the Chicago data are 2012.
- **Footnote 7 repeats "shelter"** where one of the two figures must be for a bench.
- **Draft.** It is marked draft. The 2019 article may have corrected any of these.

## Access constraints

Freely downloadable from the UIC Urban Transportation Center's linked Box file. No licence is
stated. The ridership and amenity data came from CTA and UTA. The ROSA P copy returned 403.

## Currency

Chicago 2012 and Utah 2010–2015. Stop amenities, service and fares have changed since.
