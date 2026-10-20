---
name: "SHRP 2 Report S2-L03-RR-1 — Analytical procedures for determining the impacts of reliability mitigation strategies (chapter 7 and appendices G–H, read as page images)"
description: "The second Strategic Highway Research Program's L03 report fits travel-time percentiles and the standard deviation as functions of the mean Travel Time Index (TTI), for prediction where only a mean is known. For urban freeway sections in Atlanta, Minneapolis, Jacksonville, Los Angeles, Houston and San Diego, with peak and midday pooled, it gives 80th percentile TTI = mean TTI^1.365 (RMSE 4.5%), median TTI = mean TTI^0.8601 (RMSE 6.3%) and standard deviation = 0.6182(mean TTI − 1)^0.5404 (R² .781). Appendix H revises the percentile equations to a logarithmic form, 80th = 1 + 2.1406 ln(mean TTI), and the standard deviation to 0.71(mean TTI − 1)^0.56, but gives no median equation. Each data point is one section and time slice, with its TTI distribution taken over every 5-minute period of a year, VMT-weighted, and TTI capped below at 1.0 (speeds over 60 mph set to 60). Pages 128–141, 143, 145, 150, 151 and 250–254 were read as page images on NAP's open reader; the PDF needs a NAP login and was not read."
type: report
obtained: true
retrieved: 2026-10-20
ttl_days: 365
location:
  - kind: url
    value: https://nap.nationalacademies.org/read/22806/chapter/1
    description: National Academies Press open reader; chapter pages served as page images (pages listed under "What was read")
  - kind: url
    value: https://www.nationalacademies.org/publications/22806
    description: the publication record; the PDF download asks for a NAP login (not read)
---

# SHRP 2 L03, Analytical Procedures for Reliability Mitigation

## What it is

*Analytical Procedures for Determining the Impacts of Reliability Mitigation Strategies*,
SHRP 2 Report S2-L03-RR-1, Transportation Research Board, NAP record 22806. It is a project
report of the second Strategic Highway Research Program, reliability focus area. The 2012
date is the one recorded for this round; the title page, credits and authors were not read.

Chapter 7 builds "data-poor" predictive equations: travel-time reliability metrics as
functions of the mean Travel Time Index, so that a model which forecasts only mean travel
time can also forecast its spread. TTI is travel time divided by free-flow travel time.

## What was read

Page images (GIF) from the NAP open reader, retrieved 2026-10-20:

- pp. 128–141, chapter 7, from the exploratory Alameda County data (Figures 7.3–7.4,
  Table 7.3) through the link-level Atlanta equations (7.1)–(7.3), the recurring-only
  adjustment (7.4), Table 7.4 (Seattle sections, peak periods), Table 7.5, the section-level
  urban freeway equations (7.5)–(7.15) with Figures 7.7–7.9, and the start of the signalized
  arterial section;
- pp. 143, 145, 150 and 151, later parts of chapter 7;
- pp. 250–254, Appendix G (how TTI was computed) and Appendix H (revised equations).

Pages 124–127, 142, 144, 146–149 and 152–158 of chapter 7 and pp. 255–256 were downloaded but
not read; nothing else was retrieved. The scatter plots were read by eye only; no point values were
extracted.

## What it establishes

- **How a data point is built** (Appendix G, p. 251). Lane detectors at about 0.5-mile spacing
  are aggregated to stations, extrapolated to 1–3 mile links and summed to 5–10 mile
  directional sections. Space mean speed is VMT/VHT, and TTI = max(1.0, travel rate ×
  free-flow speed), with free-flow speed fixed at 60 mph on urban freeways. Metrics were
  computed for each 5-minute period over a year. For a time slice such as the peak period, "a
  TTI distribution and its moments were computed as the VMT-weighted average of all the
  5-minute TTIs in that time slice for the entire year".
- **The mean includes incidents and weather** (p. 130; Appendix H, p. 253). The mean TTI in
  the equations is the overall mean from continuous detector data, not a recurring-only mean.
  Where a model gives only recurring congestion, overall mean TTI = 1.0274 × recurring mean
  TTI^1.2204 (R² 0.910, n = 167; equation 7.4 and H.4).
- **Link level, Atlanta** (pp. 128–130). Data from 164 detector locations, peak and midday
  combined. The equations have no intercept, so that every percentile is 1.0 when the mean is
  1.0, and fit is reported as RMSE rather than R². 95th percentile TTI = mean TTI^1.6954 (RMSE
  16.3%); 80th = mean TTI^1.3162 (7.4%); standard deviation = (mean TTI − 1)^0.5231 (60%).
- **Section level, urban freeways** (pp. 130, 138–139). Sections in Atlanta, Minneapolis,
  Jacksonville, Los Angeles, Houston and San Diego, peak and midday combined "to obtain a data
  set that had both congested and uncongested observations":

  | Metric | Equation | Fit |
  |---|---|---|
  | 95th percentile TTI | mean TTI^1.8834 | RMSE 15.7% |
  | 90th percentile TTI | mean TTI^1.6424 | RMSE 9.4% |
  | 80th percentile TTI | mean TTI^1.365 | RMSE 4.5% |
  | median TTI | mean TTI^0.8601 | RMSE 6.3% |
  | 10th percentile TTI | mean TTI^0.1524 | RMSE 5.4% |
  | standard deviation | 0.6182 (mean TTI − 1)^0.5404 | R² .781 |

  The on-time shares (7.10)–(7.14) are also given, as 1 − a(mean TTI − 1)^b.
- **Revised section-level equations** (Appendix H, p. 253). The power form fitted well below
  a mean TTI of 2.0, where most data lay, but the relationship flattened above it, more so
  for higher percentiles. Percentiles were refitted as 1 + a ln(mean TTI): 95th a = 3.6700,
  90th 2.7809, 80th 2.1406. The power form for the standard deviation "was verified, but the
  coefficients were reestimated using an expanded data set": 0.71 (mean TTI − 1)^0.56. The
  revised equations were fitted "to the same data described in this section" (p. 139). No fit
  statistics and no median equation are given.
- **Recurring and nonrecurring days in Seattle** (pp. 130–137, Table 7.4). For peak periods, a
  day with an incident or bad weather was classed nonrecurring. Nonrecurring TTI was 26.4%
  above recurring in Atlanta and 28.7% in Seattle.

## What it does not establish

- **Day-to-day variability alone.** A time slice's distribution pools every 5-minute period
  in it over a year, so it mixes variation within the peak with variation between days.
- **Any one section's percentile spread in standard deviations.** The equations are fitted
  curves through many sections. A ratio of two fitted curves describes the curves, not the
  distribution on any section.
- **The lower tail.** TTI is capped at 1.0, so speeds above 60 mph are not seen. That moves
  the lower percentiles and the mean up and shrinks the standard deviation.
- **Values of reliability.** The report predicts reliability metrics; it values none here.
- **Arterials** beyond the start of their section on p. 139.

## What else it holds, unread

The rest of chapter 7 (signalized arterials, the remaining figures), the chapters on before
and after studies, mitigation strategies and model application, Appendices A–F, and the
PDF's front matter.

## Defects

- **Table 7.4's total standard deviations repeat the recurring ones.** In every row read
  (pp. 131–137), the "Total" standard deviation equals the "Recurring" standard deviation,
  while the total mean lies between the recurring and nonrecurring means. A total spread
  cannot be smaller than the recurring spread when the nonrecurring days are both slower and
  more variable. This is an inference from the table, not a stated correction.
- **Equation numbers.** The text on p. 130 calls the section-level equations "Equations 10
  through 20" and refers to "Equations 6 through 8"; p. 139 refers to "Equation 3" for the
  adjustment. They are printed as (7.5)–(7.15) and (7.4).
- **The original and revised equations disagree.** At a mean TTI of 2.0, the original 80th
  percentile is 2.58 and the revised one 2.48; the standard deviations are 0.62 and 0.71
  [inference, computed from the printed equations].

## Access constraints

The OpenBook reader serves the pages as images, without login. The PDF download redirects to
a NAP login, which was not attempted.

## Currency

The data predate 2012. Later reliability work is said to build on these equations (SHRP 2
L07 and L08, the Highway Capacity Manual's reliability chapters); that is unchecked, and none
of it was read.
