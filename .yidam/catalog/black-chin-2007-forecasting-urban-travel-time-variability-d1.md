---
name: "Black & Chin 2007 — Forecasting travel time variability in urban areas, Deliverable D1: data analysis and model development (Hyder Consulting for the DfT, read from the Internet Archive copy)"
description: "GPS probe-vehicle (ITIS/CJAMS) link travel times for cars and LGVs on 34 routes in the 10 largest urban areas of England, January 2003 to August 2006, neutral-month weekdays only. In each 15- or 30-minute time slot the coefficient of variation (standard deviation over mean travel time, across all vehicles in that slot over the whole period) is regressed on the congestion index (mean over night-time reference travel time) and journey length. The recommended relationship is CV = 0.16 CI^1.02 d^−0.39, against 0.15 CI^0.78 d^−0.29 from the earlier Leeds and London studies. The standard deviations mix day-to-day variation with variation between drivers and a trend over the period, which the authors say they cannot separate, and are computed after removing records beyond ±4 standard deviations of the mean. The authors call the distribution right-skewed but say a normal is usually an acceptable approximation. No percentiles are reported. The executive summary, chapters 1–2, 4.1–4.3, 4.6 and 6–7, and parts of chapters 3, 4.4 and 5, were read from extracted text."
type: report
obtained: true
retrieved: 2026-10-20
ttl_days: 365
location:
  - kind: url
    value: https://web.archive.org/web/20090825212926/http://www.dft.gov.uk/pgr/economics/rdg/ttv/highwaytraveltime/traveltimevariability/forecastingtraveltime.pdf
    description: Internet Archive capture of 25 August 2009 of the DfT's PDF, 121 pages (read in part)
  - kind: url
    value: https://web.archive.org/web/20090825164409/http://www.dft.gov.uk/pgr/economics/rdg/ttv/highwaytraveltime/traveltimevariability/
    description: Internet Archive capture of the DfT page listing Deliverables D1 and D2 (read)
---

# Black & Chin 2007, Forecasting Travel Time Variability in Urban Areas (D1)

## What it is

Ian Black and Teck Kean Chin, *Forecasting Travel Time Variability in Urban Areas, Deliverable
D1: Data Analysis and Model Development*, Hyder Consulting (UK) Ltd for the Department for
Transport, report no. 0010-GD01017-TCF-02, November 2007. The work was commissioned in
February 2007, with Ian Black and John Fearon. The DfT page that listed it gives "Published: 22
May 2008, Last update: 01 October 2008". A second report, Deliverable D2 (*Model Application*,
November 2008), applies the recommended equation to two appraised urban schemes.

The DfT's own copy at dft.gov.uk is no longer served. This record was read from the Internet
Archive's capture. A query to the UK Government Web Archive's index was tried first and
answered with a CAPTCHA, which was not attempted.

## What was read

The PDF: 121 pages, 2,745,154 bytes, sha256 37dc991c1e3339f607a35ce7f5cdcfe3f9d08427e5702fc4ff9eee07ce29ab60.
Read from extracted text: the contents and lists of tables and figures, the executive summary
(pp. 1–3), chapters 1 and 2 (pp. 4–14), sections 3.1–3.4.1 (pp. 15–17), section 4.1 to the
start of 4.4 (pp. 36–39), section 4.6 (pp. 55–56), section 5.1 and Table 5.1 (p. 57), and
chapters 6 and 7 (pp. 62–65). Not read: the rest of chapter 3 (pp. 18–35), the rest of 4.4 and
4.5 (pp. 40–54), the rest of chapter 5 (pp. 58–61), and Appendices A–F, which are route lists and
graphs. Figures are charts; only titles and fitted-curve labels came through.

## What it establishes

- **Data** (pp. 7–14, Tables 2.1–2.3). ITIS/CJAMS records from GPS trackers in individual
  vehicles, January 2003 to August 2006. 34 routes, 3.6–17.2 km, in the 10 largest urban areas of
  England, chosen as typical but "of a higher standard and higher average speed limit than average
  urban roads", mostly A roads. Only cars and LGVs, excluding breakdown recovery vehicles, on
  weekdays outside school and bank holidays: 4,686,420 cleaned records.
- **What the standard deviation measures** (pp. 10–11). The authors list six sources of the
  observed spread: day-to-day variability, incidents, a trend over the 3½ years, differences
  between drivers, stops for non-traffic reasons, and data errors. "Given the data available it is
  not possible to differentiate between (a) plus (b) which is true TTV and the other variability
  sources." Between-driver spread "is likely to be small in congested conditions and large in free
  flow conditions".
- **Trimming** (pp. 11–12). Records are dropped if speed exceeds twice the limit or 100 mph, or if
  journey time lies outside ±4 standard deviations of the mean, which rejects "less than 1% of the
  data". On the shape: "The distribution is not normal being skewed to the right but it is usually
  an acceptable approximation to use normal distribution assumptions."
- **Time slots** (pp. 16, 38). Fifteen minutes in the peaks (07:00–10:00, 16:00–19:00) and 30
  minutes otherwise for single links; 30 minutes throughout for multi-link journeys. Each slot's
  CV pools every vehicle in it across the whole period. The reference travel time is the mean from
  00:00–06:00.
- **Single links** (pp. 1–2, 17). CV = α CI^β is fitted link by link. In the executive summary the
  link elasticities range "from near zero to over 3" and average 1.16 (s.d. 0.32); route averages
  are 0.82 (s.d. 0.23), range 0.35–1.32.
- **Journeys** (pp. 2, 38, 62–65). Multi-link journeys are built by matching vehicle IDs across
  links. The recommended equation is CV = 0.16 CI^1.02 d^−0.39, d in km. The constant ranges
  0.12–0.19 and the CI elasticity 0.50–1.37 across routes, and using the average rather than a
  route's own relationship gives errors of about ±27% at CI = 1 and ±31% at CI = 2. β rises with
  average link length (β = 1.39 La + 0.36, significant); the authors do not recommend applying
  that yet.
- **Against Leeds and London** (pp. 5, 55, 63). The earlier recommendation was CV = 0.148 CI^0.781
  d^−0.285, from moving-observer surveys of less than a month. The new CVs (Table 4.12) are 0.09,
  0.13 and 0.17 at CI 1.0, 1.5 and 2.0 for 5 km, and 0.07, 0.10 and 0.13 for 10 km, close to the
  old ones. The authors had expected three years of data to give higher CVs; it did not.

## What it does not establish

- **Any percentile of travel time**, and so any ratio of percentile spread to standard deviation.
  None is tabulated in what was read.
- **Day-to-day variability alone.** The standard deviations include differences between drivers
  and a trend over time, by the authors' own account.
- **The far right tail.** Trimming at ±4 standard deviations removes it before the spread is
  computed.
- **Values of reliability.** D1 values nothing. D2 applies a reliability ratio, not read here.
- **What current appraisal guidance uses.** Whether TAG's urban standard-deviation function is
  this equation was not checked.

## What else it holds, unread

The single-link results by route (chapter 3), the WLS and aggregated multi-link estimates
(4.4–4.5), the holiday-period comparison (chapter 5) and the appendix graphs. Also D2, of which
only the cover, contents and a keyword scan were seen.

## Defects

- **Two ranges for one quantity.** The executive summary gives single-link elasticities "from near
  zero to over 3"; the conclusions give "-0.5 to 6.5".
- **Survey length.** "3½ years" (p. 10) and "over 3 years" (p. 63) for January 2003 to August 2006.
- **Typing errors.** "Outliners" for outliers in a section heading, "Anaylsis", "In has been
  noted".

## Access constraints

The DfT has withdrawn the original URL. The Internet Archive copy is open. The UK Government Web
Archive's index answered a query with a CAPTCHA, so whether it holds a copy was not checked.

## Currency

Data 2003–2006, report 2007. Later DfT work on urban variability may supersede it; none was read.
