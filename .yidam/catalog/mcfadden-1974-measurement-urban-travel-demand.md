---
name: McFadden 1974 — The measurement of urban travel demand
description: "The pre-BART conditional logit study: binary car–bus models on 160 Bay Area commuters, with coefficients, values of time (wait time valued at about twice on-vehicle time), elasticities and a preliminary car–bus–BART forecast. Read in full from the author-hosted scan."
type: paper
obtained: true
retrieved: 2026-10-21
ttl_days: 365
location:
  - kind: identifier
    value: doi:10.1016/0047-2727(74)90003-6
    description: the identifier this entry was added by
  - kind: url
    value: https://eml.berkeley.edu/reprints/mcfadden/measurement.pdf
    description: the published version, a scan hosted by the author's department (read)
---

# McFadden 1974

## What it is

Daniel McFadden, "The measurement of urban travel demand", *Journal of Public Economics* 3(4):
303–328, 1974. Peer-reviewed.

## What was read

The published version in full, a scan without a text layer, read by OCR. Tables 2 and 5 were
checked against the page images. Table 2 and p. 320 were re-read from the page images of the
scan retrieved 2026-10-19 (1,785,961 bytes, sha256 66ff0f83…12e4), to reconcile the values of
time with the coefficients. On 2026-10-21 the same scan, same hash, was OCRed again at 300 dpi
and searched for the survey's date; pp. 316–318 and 324 were re-read.

## What it establishes

- **Data** (pp. 316–318). 213 households in BART accession areas of Alameda and Contra Costa
  Counties, surveyed before BART opened. 160 who commuted by car or bus, had access to both and
  had complete time and cost data form the estimation sample. Only the work-trip mode choice is
  reported.
- **Model** (Table 2, p. 319). Binary car–bus logit, by maximum likelihood, four
  specifications. Model 1, coefficient (t): car–bus cost in cents per round trip −0.00920
  (3.085); on-vehicle time × after-tax wage −0.00858 (1.263); bus walk time × wage −0.000092
  (0.021); bus first wait × wage −0.01713 (0.771); bus transfer wait × wage −0.01902 (1.365);
  family income 0.000065 (0.518); auto constant 0.1499 (0.165). Likelihood ratio index 0.306.
  Time variables are minutes one way times the after-tax wage in $/h.
- **Values of time** (Table 2; p. 320). On-vehicle time 32% of the after-tax wage and wait time
  56–62% in Model 1. "At the sample mean after-tax wage of $3.87 per hour, the value of
  on-vehicle time is $1.23 per hour and the value of wait time is $2.32 per hour". But "we
  cannot reject at the ten percent level the hypothesis that all components of travel time are
  weighed equally."
- **Walk time** (p. 320). Its coefficient is insignificant, perhaps because the model ignores
  auto access to bus, used by 22% of bus riders.
- **Further values** (pp. 320–321). "speculative, but plausible, values of $3.33 per hour for
  schedule delay, 15.5 cents per transfer", none significant at 10%, from an unpublished
  companion paper.
- **Elasticities** (Table 4, p. 325). Model 1 aggregate elasticities of bus demand: bus cost
  −0.45, bus on-vehicle time −0.46, first wait −0.17, transfer wait −0.26, car cost 0.97.
- **BART forecast** (Table 5, p. 326). Conditional logit split car 66.0%, bus 19.9%, BART
  14.1%, against 16% of the sample saying they planned to use BART. A crude scaling gives 9,658
  daily commute round trips against 9,762 observed in October 1973, "only crudely comparable".
- **Qualifications** (pp. 305, 323, 325, 327). IIA "may bias upward the sum of the predicted
  probabilities of two alternatives" with correlated unobserved attributes; the linear form "is
  justified only by convenience"; residential self-selection may exaggerate response; "as in any
  pilot study, the results reported above are tentative".

- **When the data were collected** (pp. 316–317, 324). Only bounds: the Work Travel Study
  was "undertaken to examine factors in the choice of travel mode to work among Bay Area
  residents prior to the opening of the new Bay Area Rapid Transit System"; its sample was
  planned from "Data from a previous survey and from the 1970 Census"; the BART forecast uses
  "engineering forecasts of BART service levels made in July 1972". A reinterview was planned
  for 1975.

## What it does not establish

- **A survey year or a price year.** The paper states neither, so the year of the cents in the
  cost variable, of the after-tax wage in $/hr and of family income in $/yr is not given. The
  sample's description is drawn from McFadden (1973b, ch. II), which was not read.

The four-alternative forecast of a 6.3% BART share recounted in McFadden's 2001 lecture is from
later work; this paper's forecast is the three-alternative one above. No explicit
out-of-vehicle to in-vehicle ratio is printed, nor the method by which Table 2's values of time
were computed.

## What else it holds, unread

Nothing; read in full. The companion "Measurement of urban travel demand, II" is unpublished.

## Defects

- p. 324 refers to "table 1" where Table 2 is meant.
- Table 2's values of time do not all follow from its coefficients. Time is in minutes one way
  and cost in cents per round trip, so a value as a percent of the after-tax wage is the
  time-to-cost coefficient ratio times 30. That rule gives seven of the nine printed figures to
  the integer: Model 1 wait 55.9 and 62.0 (printed 56–62), Model 2 on-vehicle 27.9 and wait 60.3
  (28 and 60), Model 3 on-vehicle 43.4 and access 9.2 (43 and 9). It does not give Model 1's
  on-vehicle 32, where −0.00858 / −0.00920 gives 28.0, or Model 4's 45, where −0.00728 / −0.01165
  gives 18.7. The coefficients were checked against the page image; they are not misread.
- The p. 320 pair, $1.23 and $2.32 per hour at a $3.87 wage, is 32% and 60% of the wage: Model
  1's printed on-vehicle figure and a wait figure that is Model 2's, and inside Model 1's 56–62.
  Which model the pair belongs to is not stated.

## Access constraints

Author-hosted scan; no licence stated.

## Currency

Data from before BART opened, the year not stated; a pilot study on a specialised sample.
