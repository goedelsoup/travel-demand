---
name: "Mott MacDonald 2008 — Estimation of DTDV functions for motorways (report for the DfT, revision B, read from the Internet Archive copy)"
description: "Day-to-day variability (DTDV) of link journey times on English motorways, from Highways Agency HATRIS data: 15-minute averages over all vehicles, January 2006 to May 2007 (the M42 from September 2002). Mean and standard deviation are taken across dates within each of 21 day types and each 15-minute period, so that predictable variation by time of day, day type and season is excluded; only cells with more than 30 days are kept, 24,688 in all. Observations flagged as incidents are dropped first; the authors understand the flag to mark journey times more than 2 standard deviations above the mean, and warn that this assumes normality and understates the standard deviation. The preferred function gives the standard deviation of journey time per km as a cubic in mean journey time per km, by link type (D3M, D3M with active traffic management, D3M with substandard hard shoulder, D4M), adjusted R² 0.68–0.94. The CV-against-congestion-index form of the July 2007 draft WebTAG fitted motorway links poorly (adjusted R² 0.38). No percentiles are reported. The main text (pp. 1–26) was read; the appendices were not."
type: report
obtained: true
retrieved: 2026-10-20
ttl_days: 365
location:
  - kind: url
    value: https://web.archive.org/web/20090825212931/http://www.dft.gov.uk/pgr/economics/rdg/ttv/highwaytraveltime/daytodayfunctionsmotorways/ddtvfunctionsmotorwayreport.pdf
    description: Internet Archive capture of 25 August 2009 of the DfT's PDF, 64 pages (main text read)
  - kind: url
    value: https://web.archive.org/web/20090825212930/http://www.dft.gov.uk/pgr/economics/rdg/ttv/highwaytraveltime/daytodayfunctionsmotorways/executivesummary
    description: Internet Archive capture of the DfT's executive summary page (read)
---

# Mott MacDonald 2008, Estimation of DTDV Functions for Motorways

## What it is

*Estimation of DTDV functions for motorways*, Mott MacDonald (ITEA division, Southampton) for
the Department for Transport, document 233697/5/B, revision B, January 2008. Revision A was
issued in October 2007. The issue record names A. Gordon and S. Sirivadidurage as originators, with
M. Wisten and C. White checking. The functions were for the INCA software, which already
included day-to-day variability but held it fixed between the do-minimum and do-something
cases; what INCA is beyond that was not read. They were needed first for a decision between widening parts of the M25 to four lanes and active traffic management with
hard-shoulder running.

The DfT's own URL no longer serves the file. This record was read from the Internet Archive's
capture.

## What was read

The PDF: 64 pages, 3,108,910 bytes, sha256 0d2df1a3843788d2e0adc05b6fe8593a5df0cecf6e79f9b0290f86722a57fc1d.
Read from extracted text: the summary, chapters 1–7 (pp. 1–26) and Appendix A (day types). Not
read: Appendices B–H, which are scatterplots, ANCOVA output and residual plots. The figures
are charts; only their captions and axis labels came through. The archived DfT summary page
repeats the report's summary.

## What it establishes

- **What DTDV is** (p. 1). What remains of variability once predictable variation is removed
  (within the day, by day type, by season) and once incidents are removed. INCA models
  incidents separately.
- **Data** (pp. 2–4). HATRIS gives, for every 15-minute period and link, the average speed and
  journey time over all vehicles, flow and a quality flag. Links: D4M on the M56 and M25; D3M
  on the M1, M4, M6 and M25; D3M with no or substandard hard shoulder on the M5 and M6; D3M
  with ATM on the M42. Data run from 1 January 2006 to 31 May 2007, and for the M42 from
  1 September 2002.
- **How the standard deviation is computed** (pp. 4–5). For each link, day type (21 of them,
  Appendix A) and 15-minute period, the mean and sample standard deviation are taken across
  dates. "By retaining the distinction by day type and time period we ensure that the standard
  deviation calculated above just represents DTDV." Cells with 30 days or fewer are dropped, and
  so are cells always at free flow, leaving 24,688. With N > 30 the 95% interval on a standard
  deviation is still about ±26%.
- **Incident exclusion** (p. 3). Data flagged as incidents in HATRIS are dropped. "Our
  understanding is that this is based on an outlier detection method which identifies
  observations for which the journey time is more than 2 standard deviations above the mean."
  The authors' two concerns: it "assumes that travel times follow a normal distribution, whereas
  there is little evidence that this is the case", and even for normal data it would drop about
  2.5% and "lead to the underestimation of the standard deviation". They tried Grubbs' test,
  log delay and an interquartile-range rule, but had no incident logs to check them against.
- **The WebTAG form fits poorly** (pp. 8–9, Table 2). CV = a CI^b D^c, which the July 2007 draft
  of WebTAG Unit 3.5.7 recommends (for whole routes, a footnote notes), gave adjusted R² 0.38 on
  these links, as did Eliasson's 2006 form. Linear, quadratic and cubic fits of the standard
  deviation of delay on mean delay, or per km on mean delay per km, gave 0.72–0.78.
- **Preferred function** (pp. 17–20, 25, Table 8). The standard deviation of journey time per km
  as a cubic in mean journey time per km, by link type, with an intercept, fitted by weighted
  least squares. Adjusted R²: D3M with ATM 0.68, D3M 0.80, D3M without hard shoulder 0.74, D4M
  0.94 (Table 7). For D3M: sd = −58.682 + 2.201 x − 1.446×10⁻² x² + 3.638×10⁻⁵ x³, with x the mean
  journey time in seconds per km. The free-flow time is 33.4 s/km.
- **Residuals** (pp. 11–12). In Stage 1 the regression residuals "follow a normal distribution
  quite well until the upper tail", suggesting a right skew. These are residuals of the fitted
  curve, not travel times.
- **Active traffic management** (pp. 23–25). At a given delay the M42 with ATM shows less
  variability than other link types. But the M42 before ATM was not a typical D3M either, so
  some of the difference is the road, not ATM.

## What it does not establish

- **Any percentile of travel time**, and so any ratio of percentile spread to standard deviation.
- **Spread between drivers.** Each observation is a 15-minute average over all vehicles, so it
  is the day-to-day spread of that average, not of one traveller's trip.
- **The untrimmed spread.** Whatever the incident flag removed is gone before the standard
  deviation is computed.
- **Route-level variability.** Correlation between links was not analysed (p. 7).
- **Urban roads**, and anything after May 2007.

## What else it holds, unread

Appendices B–H. The companion DfT report *Estimation of variability* (archived beside it) and
the earlier selection note, Mott MacDonald (2007), were not read.

## Defects

- **Wrong table reference.** Section 4.2.6 says the Stage 2 coefficients are "shown in Table 6";
  they are in Table 8.
- **Signs of t statistics.** In Table 8 the negative constants have positive t statistics
  (e.g. −89.070 with t 38.445), while other negative coefficients have negative t.
- **Table 8's title** says sd(delay/km) as a function of mean journey time per km. The report
  explains the two standard deviations are equal, but the label differs from the text.
- **The 2.5% figure.** For a normal, the share more than 2 standard deviations above the mean is
  about 2.3% [inference, from the normal distribution].
- **Typing errors.** "heteroscedasity", "homoscedasity", "maximim", "reasons by ATM".

## Access constraints

The DfT has withdrawn the original URL. The Internet Archive copy is open.

## Currency

Data 2002–2007, report January 2008. Later INCA versions and DfT motorway variability work may
supersede it; none was read.
