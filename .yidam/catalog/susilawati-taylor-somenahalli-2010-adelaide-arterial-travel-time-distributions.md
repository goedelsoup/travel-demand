---
name: "Susilawati, Taylor & Somenahalli 2010 — Distributions of variability in travel times on urban roads: a longitudinal study (12th WCTR paper)"
description: "Repeated GPS probe-vehicle runs on two Adelaide arterial routes, each run starting at about the same time of day over the first 12 months of an ongoing survey: Glen Osmond Road (16 links, 180 runs) and South Road (22 links, 67 runs). Link coefficients of variation run from 0.28 to 1.15 on Glen Osmond Road and from 0.03 to 0.78 on South Road. Kolmogorov–Smirnov tests reject the normal and the lognormal on every Glen Osmond link; on South Road the tables show the normal not rejected at 5% on six of 22 links and the lognormal on six, where the text says four and three. A Burr Type XII distribution is accepted at 5% or 1% on 10 of 16 Glen Osmond links and on 21 of 22 South Road links, and on both whole routes. Eight Glen Osmond links and one South Road link show bimodality, which the authors suspect comes from signal delay. No percentiles and no fitted Burr parameters are reported. The 18-page conference paper was read in full; the 2013 journal version was not read."
type: paper
obtained: true
retrieved: 2026-10-20
ttl_days: 365
location:
  - kind: url
    value: https://wctrs-society.com/wp-content/uploads/abstracts/lisbon/general/02093.pdf
    description: the 12th WCTR (Lisbon, July 2010) conference paper, 18 pages (read)
  - kind: url
    value: https://research.monash.edu/en/publications/distributions-of-travel-time-variability-on-urban-roads/
    description: repository record of the 2013 journal version, Journal of Advanced Transportation 47(8), 720–736, DOI 10.1002/atr.192 (not read)
---

# Susilawati, Taylor & Somenahalli 2010

## What it is

Susilawati, Michael A. P. Taylor and Sekhar V. C. Somenahalli (Institute for Sustainable
Systems and Technologies, University of South Australia), *Distributions of variability in
travel times on urban roads – a longitudinal study*, paper presented at the 12th World
Conference on Transport Research, Lisbon, 11–15 July 2010. The running header gives the
shorter title *Distributions of travel time variability on urban roads*, under which a
journal version is recorded in the *Journal of Advanced Transportation* (2013). That version
is behind the publisher's paywall and was not read; nothing here is taken from it or its
abstract.

## What was read

The conference PDF: 18 pages, 1,137,466 bytes, sha256 b18045dd5b6ab7b5797f6424cb85d1011499abd91a6cae846ab6412d54fde093.
Read in full from extracted text, including all tables. The figures (route map, a
speed-time profile, histograms and cdf plots) are images; only their captions were read.

## What it establishes

- **Data** (p. 5). GPS-equipped probe vehicles drive each route repeatedly, each run starting
  at about the same time of day, "over long periods of time (weeks and months)". The data are
  the first 12 months of an ongoing survey. Glen Osmond Road runs from the eastern suburbs into
  the Adelaide CBD: 16 links of 152–1146 m, speed limits 50 or 60 km/h, 180 runs. The South
  Road corridor has 22 links of 135–4007 m, limits 60–80 km/h, 67 runs. The authors say this
  replicates "the experiences of an individual traveller making a routine trip, such as the
  journey to work". The survey dates and the time of day were not stated in what was read,
  beyond one sample run dated 14 February 2008.
- **Spread** (Tables 1–2, pp. 7–8). Link coefficients of variation are 0.277–1.148 on Glen
  Osmond Road and 0.025–0.778 on South Road.
- **Normal and lognormal rejected** (pp. 9–10). On Glen Osmond Road, Kolmogorov–Smirnov tests
  reject both on all 16 links (significance .000). On South Road the authors say the normal
  fitted four links and the lognormal three; the table shows significance above 0.05 on six
  links for each (normal: links 1, 11, 17, 19, 20, 22; lognormal: 4, 7, 11, 17, 20, 22). Their
  conclusion: neither can represent the observed data.
- **Burr Type XII** (pp. 4–5, 11–14). On Glen Osmond Road the Burr is accepted on 10 of 16
  links (three at 5%, seven at 1%) and the generalised Pareto on six. On South Road the Burr is
  accepted on 21 of 22 links, and the generalised Pareto on 21. For whole-route travel times
  the Burr and generalised Pareto are accepted on both routes; the Weibull and gamma are
  rejected on Glen Osmond Road and accepted on South Road. The Burr's r-th moment exists only
  if ck > r, so like the stable distribution it may have no finite variance; its percentiles
  have a closed form.
- **Bimodality** (pp. 15–16). A Hartigan dip test finds bimodality at 5% on eight of 16 Glen
  Osmond links and on one South Road link. On Glen Osmond link 2, for example, 91% of runs
  form a component with mean 126.0 s and standard deviation 41.5 s, and 9% one with mean
  294.5 s and standard deviation 148.2 s. The authors suspect signal delay: an extra red phase
  can double or triple a link's time.

## What it does not establish

- **Any percentile of travel time**, and so any ratio of percentile spread to standard
  deviation. None is tabulated.
- **The fitted Burr parameters.** Only accept-or-reject results are given, so the fitted
  distributions cannot be rebuilt.
- **Freeways.** Both routes are signalised arterials.
- **How many travellers' trips the runs stand for.** One probe vehicle's runs are a sample of
  days, not of drivers.

## What else it holds, unread

The figures, as images. The 2013 journal version, and the authors' 2011 ATRF paper on Burr
regression with the same data, were not read.

## Defects

- **Counts in the text do not match the tables.** The normal is said to fit four South Road
  links and the lognormal three; the table's significance values exceed 0.05 on six links for
  each. The text may use another threshold; none is stated.
- **"Only one of the 19 links in the South Road data"** for a route described as 22 links.
- **Table numbering.** The text cites Tables 3–9, while the printed tables restart at 1 and
  2 after Tables 1 and 2 and then run 3–7.
- **Sample sizes.** The tests report df 176 for 180 Glen Osmond runs and df 47 for 67 South
  Road runs; the difference is not explained.
- **Typing errors.** "Fosgereau" for Fosgerau, "Connington" beside "Cannington".

## Access constraints

None for the conference paper, which is open on the WCTRS site. The journal version is behind
Wiley's paywall; that is inferred from the publisher, not checked.

## Currency

Data from about 2008, paper from 2010. The survey was ongoing, and later papers by the same
group exist and were not read.
