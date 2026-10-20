---
name: Sakamoto & Fujita 2015 — Empirical Analysis on the Impact of Rain Intensity on Commuters' Departure Decision on Torrential Rain Day
description: "Journal of the Eastern Asia Society for Transportation Studies 11, 311–325, free to read on J-STAGE. A paper survey handed out at two railway stations near Ichinomiya in December 2008 asked train commuters when they left for home on a normal day and on the torrential-rain evening of 28 August 2008 in the Tokai region, when train services stopped. Of 205 respondents used, 41% left within 30 minutes of their usual time, 39% left later (about 23% more than 90 minutes later) and 20% earlier (about 6% 90 minutes or more earlier). Travel time of 80 minutes or less fell from 80% of commuters to 38%. In an ordered logit, leaving earlier goes with a usual departure of 17:00–20:59 and with having checked the weather or obtained weather information while rain at the destination was 50 mm/h or more; rain at the origin was not significant. One event, recalled about four months later, a 23% response rate, and internal defects in the model table. Read in full from the publisher PDF."
type: paper
obtained: true
retrieved: 2026-10-20
ttl_days: 365
location:
  - kind: identifier
    value: doi:10.11175/easts.11.311
    description: Sakamoto & Fujita 2015, Journal of the Eastern Asia Society for Transportation Studies 11, 311–325
  - kind: url
    value: https://www.jstage.jst.go.jp/article/easts/11/0/11_311/_pdf/-char/en
    description: Publisher PDF on J-STAGE (read)
  - kind: url
    value: https://www.jstage.jst.go.jp/article/easts/11/0/11_311/_article/-char/en
    description: Publisher article page
---

# Sakamoto & Fujita 2015

## What it is

Jun Sakamoto (National Institute of Technology, Gifu College) and Motohiro Fujita (Nagoya
Institute of Technology), "Empirical Analysis on the Impact of Rain Intensity on Commuters'
Departure Decision on Torrential Rain Day", *Journal of the Eastern Asia Society for
Transportation Studies* 11 (2015), 311–325. Released on J-STAGE on 26 December 2015. Funded by
JSPS KAKENHI grant 25420540.

It asks how far rain intensity moved the time train commuters left for home on one evening of
torrential rain, 28 August 2008, in the Tokai region of Japan.

## What was read

The publisher PDF, 15 pages, 2,237,194 bytes, sha256 d4746a24…0889. Read in full from extracted
text. Figure 7 and Figure 6 were rendered and read as images; the other figures were not
rendered, and their contents below are those the text states. An earlier download of the
same URL stopped at 1,096,427 bytes and could not be parsed; it was discarded.

## What it establishes

- **The event** (sections 1 and 3). On 28 August 2008 the morning paper forecast torrential
  rain with thunderstorms, and the evening paper 130–180 mm a day. Central Japan Railway and
  Nagoya Railroad stopped trains on the Tokaido line, the Nagoya main line and the Tokaido
  Shinkansen. Some commuters slept at Nagoya station or on a Shinkansen, and stations stayed
  crowded until the next morning. The authors say the forecast put the torrential rain at about
  21:00 in Ichinomiya, where most respondents live, and at about 22:00 in Nagoya, where most
  work (section 7).
- **Survey** (section 5.1, Table 1). Paper questionnaires were handed out mainly after 21:00 at
  Ichinomiya station on 16–18 December 2008 and at Konomiya station on 16 December, and posted
  around Konomiya station on 26 December. 2,430 were handed out and 564 returned (23%). The
  analysis uses 205 respondents, which the authors compare with a required sample of 138
  computed from the 66,234 train commuters of the Eastern Owari area.
- **Questions** (Table 2). Departure time and place, mode, route, arrival time and place on a
  usual day and on 28–29 August. Whether and when respondents checked the weather directly,
  obtained weather or transport information, or contacted family. Past experience of
  torrential rain.
- **Respondents** (section 5.2, Table 3). 69% men, 59% aged 30–49, and 96% with train as their
  main mode. About 70% left from Nagoya city on both days. 78% of usual-day trips ended in
  Ichinomiya and 62% on the rain day; 12% of rain-day trips ended in Nagoya, against none on a
  usual day, which the authors read as commuters who could not get home.
- **Departure times** (section 5.2, Figure 6). 70% of commuters usually left between 19:00 and
  22:00; on the rain day 74% left between 20:00 and 23:00. A travel time of 80 minutes or less
  held for 80% on a usual day and 38% on the rain day, and 20% took 180 minutes or more.
- **Departure-time change** (section 5.2, Figure 7). Change is the rain-day departure minus the
  usual one; within 30 minutes either way counts as none. 41% did not change, 39% left later
  and 20% earlier. Read from the bars of Figure 7, about 23% left more than 90 minutes later,
  15% 30–90 minutes later, 14% 30–90 minutes earlier and 6% 90 minutes or more earlier. The
  bar readings are approximate.
- **Information** (Figure 8). 42% checked the weather directly, by looking out, just before
  leaving. 26% obtained weather information before leaving, and 13–14% obtained road and
  transport information or contacted family.
- **Rain matched to each trip** (section 4). Hourly 1 km radar–rain-gauge analysed
  precipitation from the Japan Meteorological Agency, reduced to the peak hourly value in each
  municipality. Each commuter gets the highest hourly value within about an hour either side of
  their departure, at origin and at destination. The authors say municipality size, the
  gauge data and recall all add error.
- **Ordered logit** (section 6, Table 4). The outcome runs from more than 90 minutes later (0)
  to 90 minutes or more earlier (4). Regressors: usual departure hour, dummies for rain levels
  at origin and destination interacted with checking the weather directly or obtaining weather
  information, and a usual travel time of 30 minutes or less. ρ² 0.198, 205 observations.
  - Usual departure 17:00–17:59: 5.866 (t 6.60); 18:00: 5.388; 19:00: 3.744; 20:00: 2.987;
    21:00: 1.472 (t 3.68). Earlier usual leavers moved earlier.
  - Checked the weather directly, 50 mm/h or more at the destination: 1.925 (t 3.36).
    Obtained weather information, 50 mm/h or more at the destination: 1.070 (t 1.97).
  - Checked directly, 20 mm/h or more at the destination: 0.944 (t 1.89); 30 mm/h or more:
    1.012 (t 0.87). Checked directly, 50 mm/h or more at the origin: 0.936 (t 1.55). The other
    rain terms and usual travel time have t below 1.5.
  - The authors read the destination terms as commuters expecting the rain to reach them, and
    the null origin terms as people already caught where they were.
- **Sensitivity** (section 6.3, Figures 10–12). Simulated from the model, commuters who
  usually leave at 17:00–19:00 and knew of 50 mm/h at the destination are likely to leave 30–90
  minutes or more earlier; those who usually leave at 20:00–22:00 are not likely to change.

## What it does not establish

- **A rain threshold.** The paper calls 50 mm/h "a threshold criterion". The model tests
  dummies at a few chosen levels, and the 30 mm/h destination dummy has t 0.87, so no
  threshold is estimated. The 50 mm/h terms are significant only together with checking the
  weather or obtaining information. That is an inference.
- **Why people left later.** Trains had stopped. A commuter who left work late may have chosen
  to wait, or been unable to travel. The survey records departure times, not reasons. That is
  an inference.
- **Rain separated from the disruption.** Every respondent faced the same evening of
  torrential rain, flooding and stopped trains. The usual-day comparison is a usual day, not a
  rainy day without disruption. That is an inference.
- **Ordinary rain.** The event is one extreme evening, forecast at 130–180 mm for the day.
  Nothing is said about moderate or light rain.
- **Morning trips or other modes.** Only trips home in the evening are asked about, and 96% of
  respondents are train commuters.
- **Representativeness.** 205 of 564 returns were used, without saying why, from a 23%
  response rate at two stations. Recall came about four months after the event.

## What else it holds, unread

It cites Khattak & de Palma 1997 on Brussels commuters' stated changes in adverse weather,
de Palma & Rochat 1999 on Geneva commuters, Cools et al. 2010, which this corpus holds,
Nankervis 1999 on bicycle commuting, and Sakamoto et al. 2007 (in Japanese) on returning home
by car in a downpour. None were read for this entry.

## Defects

- **The sign convention is stated backwards.** The outcome codes later departure as 0 and
  earlier as 4, so a positive coefficient means leaving earlier, as the authors then read their
  results. Section 6.2 says a positive sign means "increased propensity to change departure
  time to a later time".
- **The marginal effects do not add up.** In every row of Table 4 the columns for 30–90
  minutes later and for no change carry the same value, and a row's five effects do not sum to
  zero (−0.24 for the 17:00 dummy, +0.18 for the 50 mm/h destination term). One column is
  likely copied over another. That is an inference.
- **The thresholds contradict the model statement.** Section 6.1 sets the first cut point to
  zero, but Table 4 reports four estimated cut points starting at 0.900.
- **The conclusion contradicts the data.** It says "most did not change their departure time",
  while 59% did by the paper's own definition.
- **"About 90%" in the conclusion is a model simulation.** It is not an observed share.
- **The matching window is described two ways.** The text says two hours before or after
  departure. Its example uses only the hour before, the hour of, and the hour after.
- **Abstract figures.** The abstract's "about 60% … changed their departure time" is the 59%
  of Figure 7. Its 42% and 26% are shares checking just before departure, not over the evening.

## Access constraints

Free to read on J-STAGE. No licence is shown on the article page.

## Currency

The evening of 28 August 2008, train commuters returning from Nagoya towards Ichinomiya.
Surveyed in December 2008.
