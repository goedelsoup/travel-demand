---
name: "SHRP 2 L02 2014 — Establishing Monitoring Programs for Travel Time Reliability (Report S2-L02-RR-1, read from the ROSA P copy)"
description: "The SHRP 2 Reliability project L02 report on how agencies should monitor travel-time reliability, by List, Williams, Rouphail and others (ITRE, NC State, with Iteris, Kittelson, NISS and others), TRB 2014. It measures reliability through the whole travel-time or travel-rate distribution and tags each observation with its operating regime (congested, uncongested, transition, incident, weather, special event). It holds that the distribution of average travel times for one 5-minute slot across a year should be expected to be multimodal, its modes arising from the operating regimes, and that every reliability metric of interest follows from that distribution. In chapter 6 it warns that segment travel times are correlated, so variances cannot be added as if they were independent, and tests a comonotonicity rule, adding equal percentiles across segments, on Bluetooth-matched vehicle travel times on a 6-mile stretch of I-5 in Sacramento. The rule reproduces the route's percentiles to within about 1.5% in uncongested, low and moderate congestion and overstates them by 2–5% above the 70th percentile in high congestion. Its San Diego case study labelled each 5-minute observation with a nonrecurring event ex post facto, starting from the most extreme travel rates and searching web databases for an explanation, so events that made no outlier could be missed, as it says. In Northern Virginia it found the I-66 sensor travel times too steady to give accurate travel times under most congested conditions. No standard deviation is reported beside a percentile for the same distribution. Front matter and printed pp. 3, 9–11, 39–42, 49–50, 67–80, 90–93 and 103 were read; the rest was not."
type: report
obtained: true
retrieved: 2026-10-21
ttl_days: 365
location:
  - kind: url
    value: https://rosap.ntl.bts.gov/view/dot/4039/dot_4039_DS1.pdf
    description: the report as hosted by the USDOT National Transportation Library (ROSA P), 121 pages (front matter and the pages listed below read)
  - kind: url
    value: https://rosap.ntl.bts.gov/view/dot/4039
    description: ROSA P's record for the report
  - kind: url
    value: https://rosap.ntl.bts.gov/view/dot/3602
    description: ROSA P's record for the supporting datasets, recorded separately
---

# SHRP 2 L02 2014, Establishing Monitoring Programs for Travel Time Reliability

## What it is

*Establishing Monitoring Programs for Travel Time Reliability*, SHRP 2 Report S2-L02-RR-1,
Transportation Research Board, Washington, D.C., 2014. ISBN 978-0-309-27286-5, Library of
Congress Control Number 2014946502, © 2014 National Academy of Sciences. The authors are
George F. List, Billy Williams and Nagui Rouphail of the Institute for Transportation Research
and Education, North Carolina State University, with authors from Iteris/Berkeley Transportation
Systems, Kittelson & Associates, the National Institute of Statistical Sciences, the University
of Utah, Rensselaer Polytechnic Institute, Northwestern University and others. It is a product
of the second Strategic Highway Research Program, Reliability focus area, project L02.

The supporting datasets, recorded at ROSA P as a separate item, hold 5-minute travel times for
all days from January to September 2009 on three San Diego routes, from PeMS, according to their
readme. Three of their files are recorded as
[SHRP 2 L02 supporting datasets](shrp2-l02-2016-supporting-datasets-san-diego-routes.md).

## What was read

The PDF: 121 pages, 20,991,563 bytes, sha256
02a83f992c44f496553ef388e9caafaeefd73b9fb8b45c52b34656608c9eda37. Read from extracted text: the
front matter and printed pages 9–11 (chapter 1, reliability measures) and 67–74 (chapter 6,
segment and route travel-time distributions). On 21 October 2026 the same file, with the same
hash, was read again at printed p. 3 (executive summary), pp. 39–42 (chapter 3, nonrecurring
events and regimes), pp. 49–50 (chapter 4, nonrecurring event data), pp. 75–80 (chapter 6,
influencing factor analysis), pp. 90–93 (chapter 7, the San Diego and Northern Virginia case
studies) and p. 103 (chapter 8). Printed page numbers are the PDF's minus 10, and
they are the numbers cited here. The figures are charts, and only their captions, legends and
axis labels came through. Table 6.4 came through as text and was read in full.

## What it establishes

- **Reliability is the whole distribution** (pp. 9, 11). The project team "found it most
  fruitful to measure and assess reliability— actually consistency—through PDFs", and "all the
  reliability metrics of interest can be derived from these PDFs": planning index, buffer index,
  average, median, 95th percentile or others.
- **Multimodality is expected** (p. 10). Distributions "are often multimodal". For individual
  vehicles, two traffic streams or signal progression can cause it. "Multimodality can also arise
  when the data come from different operating conditions, as in a set of average travel times for
  the same 5-minute time slice across a year. In fact, multi­modality should be expected. Absence
  of multimodality would indicate that the operating conditions do not matter". The report calls
  these conditions regimes: congested, uncongested, transition, incident, weather.
- **Regimes on one route** (p. 11, Figure 1.4). Cumulative distributions of travel rate on I-5 in
  San Diego, from the I-805 junction to 8th Street in National City, for ten regimes: normal,
  demand, weather, special events and incident, each uncongested or high.
- **Day-to-day spread in the peak** (p. 67). On a 4,500-ft Bluetooth-monitored segment of the
  Berkeley Highway Laboratory, peak travel-rate distributions show "much more variability day to
  day": medians of 150–190 s/mi and 95th percentiles of 180–360 s/mi across days. In the
  transition to the peak they appear bimodal.
- **Segment times are correlated** (pp. 68–69). On a 6-mile stretch of I-5 in Sacramento, with
  AVI stations 39, 9, 10 and 11, individual vehicles' travel times on adjacent segments, and on
  segments two apart, are strongly correlated with each other and with the whole route's.
  "One cannot add the variances by assuming that the TT-PDFs are uncorrelated."
- **Comonotonicity** (pp. 71–74, Table 6.4, Figure 6.12). The third of three procedures for
  route distributions adds the travel times for the same percentile across segments, after
  Dhaene et al. (2002). It is "defensible if drivers are consistent". On the Sacramento data,
  Bluetooth MAC IDs seen more than once in a regime varied "almost negligible" in the
  uncongested and low-congestion regimes, more as congestion grew. Table 6.4 sets the summed
  percentiles beside the route's own for the 5th to 95th percentiles, southbound, in four
  regimes. The differences are within about 1.5% uncongested and in low and moderate congestion;
  in high congestion they exceed 1% at almost every percentile and are 2–6% above the 70th, as
  the text puts it (the table's largest is 5.15%, at the 95th). "Not only does comonotonicity
  seem to hold, but it does so in spite of the fact that the density functions are multimodal":
  all four route distributions are bimodal.

- **How regimes are labelled** (pp. 40–41, 75–79). Each observation should carry a congestion
  level (uncongested, low, moderate, high) and a nonrecurring event (none, weather, incident,
  high demand, special event, work zone), assessed at 5-minute granularity. Weather and special
  event data "are often not collected" and are perishable; the study team assembled them "ex post
  facto" "several times for the case studies and use case analyses", which "for operating
  agencies ... is not a reasonable option" (p. 40). In Use Case AE1, on the three San Diego
  routes (I-5, I-805/SR-15/I-5, I-805/SR-163/I-5), "Starting with the most extreme (largest)
  outliers, web-based databases were queried to see if explanatory nonrecurring events could be
  identified". An incident "was an accident or some other disruptive traffic event that was
  recorded in the PeMS database or some other source; weather was an inclement weather event;
  special event was an unusual event, often sports related". "A weakness of this approach is
  that nonrecurring events that do not create outliers might be missed" (p. 79). Demand was
  labelled last, where VMT per hour was more than two standard deviations above its 5-minute
  mean, or where it exceeded 70,000 VMT/h (75,000 a sentence earlier) with travel rates above
  80 s/mi for at least 30 minutes. Congestion levels came from each slot's semivariance above the year's minimum travel
  rate, with cut points 20, 40 and 120 (pp. 79–80).
- **Incident data are patchy** (p. 49). Sources "are often incomplete, many times lacking
  severity indicators, clearance times, and exact incident locations".
- **I-8 westbound** (pp. 3, 9, 41, 103). Figure ES.3, Figure 1.3, Figure 3.5 and a figure in
  chapter 8 show I-8 westbound in San Diego by regime; pp. 41 and 103 say "across a 3-month
  period". The pages read say nothing of how its labels were made.
- **I-66's sensor travel times are too steady** (p. 93). Probe-vehicle runs on I-66 were set
  against travel times estimated from the Virginia DOT's point sensors: "the steadiness of the
  travel time estimates from the sensors is not ideal for computing travel time reliability",
  and "it is highly unlikely that these sensors would provide accurate travel times under most
  congested conditions." Multistate normal models fit loop-detector travel-time distributions
  "better than normal or lognormal distributions"; three states usually suffice in the peak and
  two off-peak.

## What it does not establish

- **Any standard deviation paired with a percentile** of the same distribution, and so any
  ratio of a percentile spread to a standard deviation, in what was read.
- **How Table 6.4's distributions were pooled.** They are of individual vehicles within a
  regime; which days, times of day and months went in was not stated in the pages read.
- **That comonotonicity holds elsewhere.** One 6-mile route, one direction.
- **Values from the figures.** No values were read from Figures 1.2–1.4, 6.5–6.12, 6.14–6.17.
- **How the I-8 labels in the deposited data were made.** The method is set out for Use Case
  AE1 only; the I-8 analysis is described in the Guide's appendices, which were not read.

## What else it holds, unread

Chapter 2, most of chapters 3–5, chapter 6 beyond p. 80, chapter 7 beyond p. 93 and chapter 8
beyond p. 103: the survey of monitoring systems, sensor spacing, the transit, Sacramento,
Atlanta and New York/New Jersey case studies and the validation. The Guide and its appendices,
where the case studies are set out in detail, were not read.

## Defects

- **Coefficient of variation inverted** (p. 72). The text defines it as t̃ / s̃, mean over
  standard deviation; the coefficient of variation is the standard deviation over the mean.
  The plotted values, 0–0.8, fit the usual definition. [inference]
- **Table 6.4's sums.** The "Sum" column is about twice the sum of the three segment columns
  shown beside it (uncongested 80th: 1.012 + 1.000 + 1.056 = 3.068 against a Sum of 5.692), while
  the Sum matches the route's own percentiles. Either a segment column is missing or the segment
  columns are in another unit. [inference, from the arithmetic]
- **Unsigned differences.** The Diff column gives magnitudes only. In every regime the summed
  low percentiles fall below the route's and, in high congestion, the summed high percentiles
  lie above it, which the column hides. [inference, from the table]
- **Years.** The executive summary (p. 3) dates the I-8 data "several months in 2011", and Use
  Case AE1 (p. 76) takes "2011, all weekdays"; the deposited I-8 file runs from November 2008 to
  February 2009 and the three route files are from 2009
  ([supporting datasets](shrp2-l02-2016-supporting-datasets-san-diego-routes.md)).
- **Demand threshold** (p. 79). "75,000 VMT/h" and then "70,000 VMT/h" for the same rule; the
  justification that follows uses 70,000.
- **One figure described three ways.** The same I-8 cumulative distributions are read as
  incidents in heavy congestion, 70 s/mi at the median and 110 at the 90th percentile (p. 3);
  as inclement weather in heavy congestion, against 52 and 58 s/mi without it (p. 41); and as
  incidents, against 58 and 65 s/mi without them (p. 103).
- **Typing errors.** "Cumulative Precentile" in Figure 6.8; "cumulative density functions" for
  cumulative distribution functions (Figure 1.4).

## Access constraints

The ROSA P copy is open, as is the National Academies Press edition (doi 10.17226/22612, not
read).

## Currency

Report 2014. The San Diego datasets deposited are from 2008–2009, though the report dates its use cases 2011; the dates of the Sacramento and Berkeley data were not read. Later SHRP 2 implementation guides and FHWA reliability
monitoring work may supersede it; none was read.
