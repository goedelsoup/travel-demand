---
name: "van Lint, Tu & van Zuylen 2004 — Travel time reliability on freeways (WCTR Istanbul conference paper, read from the WCTRS copy)"
description: "Day-to-day travel-time distributions on one freeway route, the 6.5 km eastbound A20 on Rotterdam's northern beltway, for every 15-minute departure period from 6:00 to 20:00 on each day of the week through 2002. Travel times come from loop-detector speeds via the PLSB trajectory algorithm, and each day's value for a period is the median of its 15 one-minute departures, so within-period spread between departures is removed. The paper describes each day-of-week and time-of-day cell by three percentiles, proposing a skew measure (T90 − T50)/(T50 − T10) and a width measure (T90 − T10)/T50. The skew is about 1 in free flow, 10–15 where congestion sets in or dissolves, and far below 1 in severe congestion, peaking near 11 at widths of 0.4–0.5. It argues that mean and variance obscure rare high travel times, reports no standard deviation and no 80th percentile, and fits a neural network to predict the three percentiles. All 11 pages were read; the equations and figures are images, so the measures were taken from the text's verbal definitions."
type: report
obtained: true
retrieved: 2026-10-20
ttl_days: 365
location:
  - kind: url
    value: https://wctrs-society.com/wp-content/uploads/abstracts/istanbul/328.pdf
    description: the paper as hosted by the World Conference on Transport Research Society, 11 pages (read in full)
  - kind: url
    value: https://research.tudelft.nl/en/publications/travel-time-reliability-on-freeways
    description: TU Delft's bibliographic record (read; it lists no file)
---

# van Lint, Tu & van Zuylen 2004, Travel Time Reliability on Freeways

## What it is

J.W.C. van Lint, H. Tu and H.J. van Zuylen, "Travel time reliability on freeways", Transportation
and Planning Department, Delft University of Technology. TU Delft's record lists it in the CD-ROM
of selected papers of the 10th World Conference on Transport Research, Istanbul, 4–8 July 2004,
pp. 1–13, and says no more. The copy read has 11 pages and was hosted by the WCTR Society, under a
path for abstracts. It is part of the Regiolab-Delft project, sponsored by the Dutch Ministry of
Public Works, Water Management and Infrastructure.

The same group later developed this work into a 2005 TRB paper on the width and skew of the
day-to-day distribution and a 2008 *Transportation Research Part A* article, "Travel time
unreliability on freeways: why measures based on variance tell only half the story". Neither
was read here: the TRB paper was not found open, and the article is published by Elsevier.

## What was read

The PDF: 11 pages, 351,274 bytes, sha256
a443266b842e301fdc410d536bc993220782d7989ddfdac436a34804885ff69d, made from a Word file on
5 December 2004. All of it was read from extracted text. The equations (1)–(5) and Figures 1–5
are images, and no values were read from them. The two measures are taken from the text's
definitions in words. Pages are cited by the numbers printed on them, which match the PDF's.

## What it establishes

- **The distribution is day-to-day at a fixed departure time** (pp. 2–3). Within one departure
  period, vehicles' travel times differ because of drivers and traffic dynamics; for one-minute
  periods that spread is "approximately normal and stationary", after van Lint's earlier work.
  "Here we will explore day-to-day variability travel times only." Travel times were estimated
  by the PLSB trajectory algorithm, from loop detectors about every 500 m, for every departure
  minute from 6:00 to 20:00 through 2002. Each day's value for a 15-minute period is "the median
  value (50 percentile) of the available 15 travel times". The distributions are taken per day
  of week and period: 56 × 7 = 392 cells (p. 8, footnote 4).
- **The route** (p. 2). The 6.5 km eastbound A20 "between Rotterdam Centre and Rotterdam
  Alexander polder", part of the northern beltway around Rotterdam, "densely used".
- **What the percentiles show** (pp. 3–4). Figure 1 plots the 5th, 10th, 25th, 50th, 75th, 90th
  and 95th percentiles against time of day for Thursdays, Fridays and Saturdays. On Fridays there
  is no morning peak in more than half the cases. On Saturdays there was no congestion in 75% of
  cases, but in 5% travel times were three times the uncongested 4 minutes.
- **The two measures** (p. 4). Skew is "the ratio of the distance between the 90th and 50th
  percentile and the distance between the 50th and 10th percentile". Width is "the ratio of the
  range of travel times in which 80% of the observations around the median fall into, and the
  median travel time", which is (T90 − T10)/T50.
- **How the shape moves through the day** (pp. 4, 6, 8). Width rises steeply with median travel
  time up to a threshold, then levels off or falls. Skew is "up to ten times larger" between free
  flow and congestion than in either; it rises almost exponentially with width, reaching a maximum
  of about 11 at widths of 0.4–0.5, where the scatter splits into two branches. In the
  conclusions: skew is about 1 in free flow, 10–15 where congestion sets in or dissolves, and
  "very small (<<1)" in severe congestion. Just before or after the peak, most days are near free
  flow and a few are congested; inside the peak, most days are congested and a few are not.
  The authors add that the 15-minute binning may influence the skew in transitions.
- **Against mean and variance** (pp. 1–2). Mean and variance "tend to obscure rare but relevant
  high travel times", and because the distribution is sometimes sharply skewed, mean and standard
  deviation "are not very useful in reconstructing the travel time distribution nor as indicators
  of reliability". Percentiles are preferred as more robust, after Bates (2001) and Bates et al.
  (2002).
- **Prediction** (pp. 7–8). A feed-forward neural network with time of day and day of week as
  inputs predicts the 10th, 50th and 90th percentiles, trained on 2002 and tested on 2001. The
  authors call it almost unbiased with considerable residual error. Month of year was left out
  because each day-of-week, time-of-day and month cell had only 4 or 5 values.
- **Adding within-period spread back** (p. 10). The authors propose treating the within-period
  variance as independent of the day-to-day variance and superimposing the two.

## What it does not establish

- **Any standard deviation**, and so any ratio of a percentile spread to a standard deviation.
- **Any 80th percentile.** The measures use the 10th, 50th and 90th.
- **Values from the figures.** The percentile curves and scatter plots were not read; only the
  values stated in the text are recorded.
- **Spread between drivers.** Taking the median of 15 one-minute departures removes it, and much
  of the spread within the period.
- **Whether the skew pattern holds elsewhere.** One route, one direction, one year.
- **Which travel times count as incidents.** No trimming or incident removal is described.

## What else it holds, unread

Nothing in the paper was left unread. The values behind Figures 1–5 are not in the text.

## Defects

- **Direction of skew.** The paper calls distributions just before or after the peak, with most
  days near free flow and a few long delays, "skewed to the left", and those inside the peak,
  with most days congested and a few fast, "skewed to the right" (p. 6, footnote 2). In the usual
  convention, a long upper tail is skew to the right, so the labels are reversed; the skew
  measure itself, large when the upper tail is long, follows the usual sense. [inference]
- **Missing symbol.** "until some threshold value of median travel time (in this case 0.2)" on
  p. 4: 0.2 is a value of the width measure, as p. 6 uses it, not of median travel time in
  seconds. [inference]
- **Typing errors.** "dissolve. Practically" without its closing parenthesis, "larger then",
  "per tupelo", "super impose".

## Access constraints

The WCTRS copy is open. The 2005 TRB paper and the 2008 journal article that develop the work
were not found open and were not read.

## Currency

Data 2001–2002, paper 2004. The 2008 journal article supersedes it as the group's fuller
account; it was not read.
