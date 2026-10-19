---
name: Sun et al. 2025 — Analysis and dynamic prediction of bus dwell time under rainfall conditions
description: "Promet – Traffic&Transportation 37(1), 105–121, open access. 409 bus stops observed on video at eight two-berth stops in Shenyang, China, April–September 2023, 288 of them in rain. Reports longer dwell in rain at the same boarding count (one-way ANOVA), then fits neural-network dwell predictors. Its own correlation table gives rain level −0.07 with boarding loss time and 0.13 with dwell time, against the text's claim of a positive boarding-loss correlation, and no dwell means by rain level are reported. Read in full."
type: paper
obtained: true
retrieved: 2026-10-19
ttl_days: 365
location:
  - kind: identifier
    value: doi:10.7307/ptt.v37i1.593
    description: Sun, Yang, Dong, Lu & Wang 2025, Promet – Traffic&Transportation 37(1), 105–121
  - kind: url
    value: https://traffic2.fpz.hr/index.php/PROMTT/article/download/593/202
    description: Publisher PDF (read)
---

# Sun et al. 2025

## What it is

Baoyun Sun, Yaping Yang, Lei Dong, Honglin Lu and Zimin Wang (Shenyang Jianzhu University),
"Analysis and Dynamic Prediction of Bus Dwell Time Under Rainfall Conditions", *Promet –
Traffic&Transportation* 37(1), 105–121, 2025. Peer-reviewed, licensed CC BY 4.0.

It describes bus dwell time and its components at stops under four rain levels, tests whether
dwell differs between rain and no rain, and fits support-vector, nearest-neighbour and
backpropagation neural-network models to predict dwell in rain.

## What was read

The publisher PDF, 17 pages, 1,439,526 bytes, sha256 0cf0ea6d…236f. Read in full, references
included. Pages 110 (Figures 2 and 3) and 112 (Figures 6 and 7, Table 4) were rendered and read
as images.

## What it establishes

- **Setting** (section 3.1). Eight linear, two-berth stops without bus lanes in Hunnan new
  district, Shenyang. Two observers filmed each stop event from the front and rear doors.
- **Rain** (Tables 1–2). Hourly rainfall from a monitoring station at Nanta Park, about 5.5 km
  away, in four levels: under 0.5 mm/h, 0.5–2, 2–6 and over 6. Nine rain days from April to
  September 2023, at 1–12 mm/h.
- **Sample** (Tables 3 and 5). 409 stop events: 121 without rain, 192 in light, 54 in moderate
  and 42 in heavy rain.
- **Dwell.** In the scatter (Figure 3), dry-weather dwell is mostly 10–30 s and rainy-weather
  dwell 10–40 s, more dispersed.
- **Difference tests** (Tables 6–7). At the same boarding count, dwell differs between rain and
  no rain for 0 and 3–9 boarders (p≤0.05, one-way ANOVA). Among the three rain levels it differs
  for 0 and 1 boarder (p<0.05), not for 2–5. Means and directions are not tabled.
- **Correlations with rain level** (Figure 2). Dwell time 0.13. Boarding loss time −0.07.
  Deceleration into the stop 0.24 and acceleration out 0.17. Peak period 0.46. Boarding count
  0.08.
- **Boarding loss time** (Table 4). Means of 2.92 s in light rain (n=102), 2.59 s in moderate
  (n=46) and 2.72 s in heavy (n=18). No dry-weather row is given.
- **Prediction** (sections 5.2–5.4). Trained on one stop's 202 rainy events and tested on the
  other 86. The tuned neural network reaches R² 0.77 against 0.32 for the support-vector model.
- **Mechanism** (section 4). The authors attribute longer boarding in rain to passengers
  closing umbrellas and to boarders arriving at the door spread out. Neither is timed.

## What it does not establish

- **A rain effect on boarding loss time.** The text says it rises with rain. The correlation
  table gives −0.07, and the rain-level means do not rise.
- **A size for the rain effect on dwell.** No dwell means by rain level, and no rain
  coefficient, are reported.
- **Rain apart from time of day.** Rain level correlates 0.46 with the peak period, and the
  difference tests do not separate them. This is an inference.
- **Waiting, ridership or mode choice.** None is measured. The statement that rain lowers
  boarder numbers rests on the boarding-count histograms, with no test.

## What else it holds, unread

It cites Novales et al. 2021 on boarding lost time, which this corpus holds, and Bladikas, Tsai &
Chien on bus travel time under adverse weather, Stover & McCormack 2012 on Pierce County
ridership, Tirachini 2013 and Milkovits 2008 on dwell time. Only Novales et al. was read.

## Defects

- **Text and correlation table disagree on boarding loss time.** Section 4 and the conclusions
  say it correlates positively with rain level. Figure 2 gives −0.07.
- **Table 3's headings are swapped.** "Rainy conditions" sits over level 0 and "Non-rainy
  conditions" over levels 1–3. The totals, 121 and 288, show level 0 is the dry column.
- **Table 2's title** says "from September to June". The dates run April to September 2023.
- **Table 4** has no dry-weather row, though the text compares rain levels to dry weather.
- **Rain from 5.5 km away, hourly.** Whether it was raining at the stop during each event is
  not checked.
- **Equation 9** labelled the RBF kernel is the polynomial kernel.

## Access constraints

Open access under CC BY 4.0 from the publisher.

## Currency

April–September 2023, Shenyang.
