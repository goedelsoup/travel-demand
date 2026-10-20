---
name: "Mott MacDonald 2008 — Estimation of variability functions for additional inter-urban road types (report for the DfT, revision B, read from the Internet Archive copy)"
description: "Continuation of Mott MacDonald's motorway DTDV report, with the same method: HATRIS 15-minute averages over all vehicles, incident-flagged data dropped, standard deviation of journey time per km taken across dates within each day type and 15-minute period, cells with 30 days or fewer dropped. It fits the standard deviation of journey time per km as a weighted cubic in mean journey time per km for four more link types: four- and three-lane controlled motorways (M25 J13–15 in 2003; M42 J3a–7 under mandatory variable speed limits, 2005–06), dual two-lane all-purpose roads with grade-separated junctions (A1, A14, A21, A27, 2006–07) and narrow 60 mph single carriageways (A46, A49, 2006–07). Adjusted R² is 0.42–0.61 weighted and 0.63–0.81 unweighted; road type matters significantly (ANCOVA). Controlled motorways are less variable than ordinary ones at a given journey time, and the single carriageways least variable of all, which the authors find counterintuitive. Appendix E states that the July 2008 draft of WebTAG Unit 3.5.7, Annex B, recommends CV = 0.16 CI^1.02 d^−0.39 for urban areas, and that this is a standard deviation of origin–destination travel times while the report's are of link journey times. No percentiles are reported. The summary, chapters 1–6 and Appendix E were read."
type: report
obtained: true
retrieved: 2026-10-20
ttl_days: 365
location:
  - kind: url
    value: https://web.archive.org/web/20090902204657/http://www.dft.gov.uk/pgr/economics/rdg/ttv/highwaytraveltime/daytodayfunctionsmotorways/estimation-variability.pdf
    description: Internet Archive capture of 2 September 2009 of the DfT's PDF, 40 pages (main text and Appendix E read)
---

# Mott MacDonald 2008, Estimation of Variability Functions for Additional Inter-Urban Road Types

## What it is

*Estimation of variability functions for additional inter-urban road types*, Mott MacDonald (ITEA
division, Southampton) for the Department for Transport, document 233697/9/B, revision B,
November 2008. The report names S. Sirivadidurage as originator. It continues
[Mott MacDonald 2008, motorways](mott-macdonald-2008-dtdv-functions-motorways.md) (233697/5/B),
whose method it says it follows "essentially the same", and gives functions for the INcident Cost
benefit Assessment software (INCA).

The DfT no longer serves the file at its own URL. This record was read from the Internet
Archive's capture, which sits in the same directory as the motorway report.

## What was read

The PDF: 40 pages, 1,242,662 bytes, sha256 81a71d63cfdb764fae14c610c3050dea19caa0c90752b8456ccf56152b6fd49a.
Read from extracted text: the contents, the summary (p. S-1), chapters 1–6 (pp. 1–22) and
Appendix E (pp. 30–31). The figures are charts; only their captions, legends and axis labels came
through. Appendices A–D, F and G (ANCOVA output, residual and Q-Q plots) were seen only in passing.

## What it establishes

- **Sites and periods** (pp. 2–3). D4CM: M25 J13–15, 2003, before widening. D3CM: M42 J3a–7,
  29 November 2005 to 11 September 2006, with mandatory variable speed limits but before
  hard-shoulder running. D2APMS (dual two-lane all-purpose with marginal strips, grade-separated
  junctions only): sections of the A1, A14, A21 and A27, January 2006 to May 2007. SC: narrow
  (under 7.3 m) 60 mph single carriageways on the A46 and A49, January 2006 to June 2007. Dual
  two-lane roads without marginal strips were dropped because their data were inconclusive.
- **The standard deviation is the motorway report's** (pp. 3–4). Incident-flagged HATRIS data are
  excluded, with the method referred back to the motorway report. Mean and sample standard deviation
  of journey time per km are taken across dates within each day type and 15-minute period, which
  "just represents DTDV and excludes seasonal, day type, and within-day effects". Only cells with
  N > 30 are kept, and the authors note the 95% interval on a standard deviation is still about
  ±26%. On controlled motorways, delay is measured against 70 mph free flow, not the temporary
  limit, because drivers setting out do not know which limit they will meet.
- **What the function must feed** (p. 6). "The key measure of variability/reliability is the
  standard deviation of OD journey times", and the link function has to feed that calculation.
  INCA works with flow groups, not hours, so higher post-peak than pre-peak variability, observed
  by Eliasson (2006), cannot be represented. HATRIS averages all vehicles, so light and heavy
  vehicles cannot be separated.
- **Fits** (pp. 8–10, Tables 1–3). Weighted least squares cubic in mean journey time per km, with
  points above 80 s/km excluded. 11,955 points: D4CM 7,128, D3CM 498, D2APMS 494, SC 3,835. Adjusted
  R² weighted: D4CM 0.61, D3CM 0.42, D2APMS 0.44, SC 0.42; unweighted: 0.81, 0.72, 0.67, 0.63. The
  weighted fits are kept because their residuals are homoscedastic. Q-Q plots show the residuals
  "follow a normal distribution to some level"; these are residuals of the fit, not travel times.
  For SC: sd = −55.344 + 3.295 x − 6.392×10⁻² x² + 4.221×10⁻⁴ x³, with x in s/km.
- **Road type matters** (pp. 7, 13–16, 20). ANCOVA finds separate functions by road type a
  significant improvement, and no statistical justification for pooling D3M with D4M or the
  managed motorways together. Controlled motorways are less variable than ordinary ones at a given
  journey time, which the authors attribute to flow smoothing. The SC links are the least
  variable of all, which they call counterintuitive and put down to unrepresentative, mostly rural,
  lightly trafficked sites. They recommend further investigation of SC.
- **The draft WebTAG urban function** (pp. 30–31, Appendix E). "Draft WebTAG 3.5.7 Annex B (DfT,
  2008) recommends" CV = 0.16 CI^1.02 d^−0.39 for urban areas, the equation of
  [Black & Chin 2007](black-chin-2007-forecasting-urban-travel-time-variability-d1.md). The authors
  rewrite it as SD = 0.16 (mean JT)^2.02 (free-flow JT)^−1.02 d^−0.39 and say a meaningful comparison
  with the SC curve is difficult: theirs is the standard deviation of link journey times, the draft
  WebTAG one of origin–destination travel times, and the urban roads behind it had free-flow
  speeds of 23–29.2 mph. At 10 km the draft WebTAG curve is less variable than SC; at 1 km the two
  are much closer.

## What it does not establish

- **Any percentile of travel time**, and so any ratio of percentile spread to standard deviation.
- **Spread between drivers.** As in the motorway report, each observation is a 15-minute average
  over all vehicles.
- **The untrimmed spread.** Incident-flagged data are removed before the standard deviation is
  computed.
- **What WebTAG adopted in the end.** Appendix E cites the July 2008 draft. Whether the final unit,
  or current TAG, kept the equation was not checked.
- **Urban roads, standard or wide single carriageways, or anything after mid-2007.**

## What else it holds, unread

Appendices A–D, F and G: ANCOVA tables and residual plots. The selection note Mott MacDonald (2007)
and the INCA 4.0 user documentation it cites were not read.

## Defects

- **Units in Appendix E.** The draft WebTAG curve is said to apply "beyond 740sec/km (the free flow
  journey time at 30mph)". At 30 mph a kilometre takes about 75 s; about 746 s is the time for the
  10 km route of Figure E.1. [inference, from the arithmetic]
- **Signs of t statistics.** In Tables 3 and 5, several negative coefficients have positive t
  statistics (e.g. the SC constant −55.344 with t 178.564).
- **Table titles.** Tables 3 and 5 say sd(delay/km), and the text and Tables 1–2 say journey time
  per km.
- **Typing errors.** "heteroscedasity", "homoscedasity", "toad type", "the variability functions … focuses".

## Access constraints

The DfT has withdrawn the original URL. The Internet Archive copy is open.

## Currency

Data 2003–2007, report November 2008. Later INCA versions and DfT variability work may supersede it;
none was read.
