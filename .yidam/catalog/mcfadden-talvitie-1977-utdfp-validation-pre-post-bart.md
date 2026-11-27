---
name: "McFadden, Talvitie & Associates 1977 — Validation of disaggregate travel demand models: some tests (UTDFP Final Report Vol. V, Part II, Chapter 3)"
description: "Chapter 3 of Part II of Demand Model Estimation and Validation, Urban Travel Demand Forecasting Project Phase 1 Final Report Series Vol. V (Institute of Transportation Studies, University of California, June 1977), read in full from a re-typeset PDF of 2000. Work-trip multinomial logits estimated on Bay Area workers before BART, on four alternatives, forecast the choices of a post-BART sample of 635 among seven, with BART's alternative-specific effects set by project judgment. The focus model (Model 11) was arrived at after work on the post-BART data had begun; the strictly pre-BART Model 9 forecasts worse. Unconditionally Model 11 predicts BART at about 12.3% of work trips against about 6.8% observed, BART with walk access at 7.5% against 0.63%, and transit as a whole 37% too high. Conditional on BART with walk access not being chosen, the four such choosers removed (n = 631), it predicts BART at 6.34% against 6.18%. These are the figures of McFadden's 2001 Nobel lecture. A same-specification re-estimate on the post-BART sample is 'fairly similar' but values walk time higher and gives BART with walk access a significantly negative constant. The chapter traces the errors to that alternative's non-genericity and to post-BART walk times coded too short, a conclusion it calls tentative. Networks are for 1972 (pre-BART) and 1975 (post-BART); no price year is stated anywhere in the volume. No author of the chapter is named."
type: report
obtained: true
retrieved: 2026-10-21
ttl_days: 365
location:
  - kind: url
    value: https://eml.berkeley.edu/wp/utdfp/vol5/ii-3.pdf
    description: Part II, Chapter 3, pages 110–135, re-typeset PDF created 26 April 2000 (read in full)
  - kind: url
    value: https://eml.berkeley.edu/wp/utdfp/vol5/pdf.zip
    description: All 19 PDFs of Vol. V in one archive (downloaded; searched for dates and a price year; Part III Chapter 1 and Part IV Chapter 4 read at the lines cited)
  - kind: url
    value: https://eml.berkeley.edu/~mcfadden/utdfp5.html
    description: Index page of Vol. V on Daniel McFadden's site, with the permission notice
---

# McFadden, Talvitie & Associates 1977, Vol. V, Part II, Chapter 3

## What it is

"Validation of Disaggregate Travel Demand Models: Some Tests", Chapter 3 of Part II of
*Demand Model Estimation and Validation*, by Daniel McFadden, Antti P. Talvitie and
Associates, Urban Travel Demand Forecasting Project Phase 1 Final Report Series, Vol. V,
Institute of Transportation Studies, University of California, June 1977, report
UCB-ITS-SR-77-9. Other chapters of the same volume are recorded as
[McFadden, Talvitie & Associates 1977, trip timing](mcfadden-talvitie-1977-utdfp-trip-timing-work-auto.md)
and [McFadden, Talvitie & Associates 1977, transferability](mcfadden-talvitie-1977-utdfp-transferability-mode-choice.md).
The chapter names no author. A project report, not peer reviewed as read.

## What was read

- **The chapter.** 26 pages, 126,995 bytes, sha256
  82e224d9d4db30622cede535a02667564a01fcccbfacd0e005ab315cc1fefe80, created 26 April 2000;
  read in full from extracted text, with Tables 15–19. Printed pages 110–135.
- **The archive.** 2,291,174 bytes, sha256
  3f5d8aa28e5e97c279b3ab72ac35215639588ddf588c6dde99f54e7b5e8c0f72; 19 PDFs dated 26 April
  2000. All were converted to text and searched for years of the 1970s and for a price year,
  price index or deflator. Beyond this chapter only the lines cited below were read:
  - Part III, Chapter 1 (158,926 bytes, sha256
    68540b25d6370595a3aa5a7f0b2da3a49d7f23453c56863e8c762de6f2efcae9), page 154;
  - Part IV, Chapter 4 (361,952 bytes, sha256
    a87a92d64f70974edea92c02eec8d3dc60a2f28e4d98c4818081a52748b0f5c7), the footnote on page
    334;
  - Part IV, Chapter 6 (57,529 bytes, sha256
    807bc51ef428b85507ec95d6d6f124c6af365ea761eea03a3dc59122c9e675d8), page 399, read
    2026-11-27 for the date of the auto–bus survey.

## What it establishes

- **Design** (pages 110–113). Logits estimated on workers interviewed before BART opened,
  over four alternatives: auto alone, carpool, bus with walk access, bus with auto access. The
  same people were interviewed again after BART opened. Because of attrition, the post-BART
  sample was "augmented ... with new respondents". The forecast adds BART with walk, bus and
  auto access, seven alternatives in all, by the IIA property. The BART constants were set
  "based on subjective judgments by project personnel"; the chapter calls this "a weak link in
  the forecasting process".
- **Which model** (pages 110, 121). Model 11 is the focus. It is "the most complex and the
  best predictor with pre-BART data", but it "was developed after the post-BART model
  estimation had begun", and a footnote says it was "'discovered' after some experience using
  post-BART data". Its changes from Model 9 are defended by tests run on pre-BART data. The
  "truly pre-BART" best model is Model 9.
- **Unconditional forecast** (Table 15, page 115; n = 635). Predicted against actual shares,
  in percent:

  | Alternative | Predicted | Actual |
  |---|---|---|
  | Auto alone | 53.19 | 59.53 |
  | Bus, walk access | 11.37 | 10.71 |
  | Bus, auto access | 2.202 | 1.417 |
  | BART, walk access | 7.529 | 0.6299 |
  | BART, bus access | 0.8236 | 0.9449 |
  | BART, auto access | 3.938 | 5.197 |
  | Carpool | 20.95 | 21.57 |

  BART in all is 12.29 predicted against 6.77 actual, and transit in all 25.86 against 18.89,
  37% too high. [inference, from the table's sums] Root mean squared error 9.53; 50.82% of
  choices correctly predicted, against 41.54% for constants fitted to the post-BART shares and
  29.21% for constants from pre-BART shares alone. Only four people in the sample chose BART
  with walk access.
- **Simpler models** (Table 16, page 123). Model 9 forecasts with root mean squared error
  11.82, Model 8 15.06 and the "naive" Model 12 18.33. Every one predicts BART with walk access
  at 7.5% to 10.6% against 0.63%.
- **Conditional forecast** (Table 15A, page 120; Table 19, page 133; n = 631). With the four
  BART-with-walk-access choosers removed, and that alternative removed from every choice set,
  Model 11 predicts BART with bus access 1.053% and with auto access 5.286%, against 0.951% and
  5.230%; auto alone 55.84% against 59.90%; carpool 22.89% against 21.71%. Root mean squared
  error 4.67. Predicted shares carry standard errors in Table 15A: auto alone 11.4, carpool
  10.7, bus with walk 3.4, bus with auto 1.4, BART with bus 0.5, BART with auto 2.4.
- **Post-BART re-estimate** (Table 17, pages 125–128). The Model 11 specification fitted to the
  post-BART sample (635, against 771 pre-BART): "The estimates are fairly similar." Cost enters
  as "cost divided by post-tax wage, in cents divided by cents per minutes", −0.0266 against
  −0.0284 pre-BART. Values of time as a percent of the wage, post-BART (pre-BART): auto
  on-vehicle 178 (227), transit on-vehicle 74 (91), walk 338 (243), transfer and wait 165
  (190), initial headway 109 (112). BART with walk access has a constant of −2.28 (t 3.36),
  where the forecast had set it to zero, the bus-with-walk value. The chapter says this
  "suggests that the test for the [e]quality of the pre- and post-BART coefficients must be
  rejected", tempered by the four choosers it rests on.
- **IIA is not the main cause** (Table 18, page 131; n = 639). Two models without the IIA
  property, a "maximum" and a "log-sum" model, overpredict transit by 35% and 22%, against the
  logit's 37%.
- **Causes** (pages 131–135). Non-genericity of BART with walk access: its unobserved
  attributes are not those of the bus with walk access. And walk times: networks were built for
  1972 (pre-BART), adjusted from a 1965 network, and 1975 (post-BART), adjusted from a 1976
  network scaled down from 1968, with walk links not changed. Mean bus walk time is 1.78 times
  as long in the pre-BART as in the post-BART sample, so "it seems that the post-BART walk times
  were coded to be too short". One hypothesis offered is that some "were intentionally coded low
  in order to predict a large BART patronage". The conclusion, "like any ex post conclusion, is
  tentative."
- **Survey years elsewhere in the volume.** Part III, Chapter 1 (page 154) estimates on "a
  sample of workers taken in the San Francisco Bay Area during 1975". Part IV, Chapter 4 (page
  334, footnote): "Of about 100 working travelers in 1972 only about twenty percent had the same
  origin and destination in 1975 (UTDFP panel travel survey)." Part IV, Chapter 6 (page 399),
  summarising Johnson's attitudes studies (Vol. VI): "The first study examined choices between
  auto and bus commuting; it was based on a 1972 home interview survey of 213 people." The
  second used "a 1975 mailback follow-up survey of 125 people". [verified] The page does not
  cite McFadden (1974); that its 213 are the 213 households of
  [McFadden 1974](mcfadden-1974-measurement-urban-travel-demand.md), pre-BART, auto against
  bus, in the Bay Area, rests on the match of size, choice set, place and period. [inference]
- **The 2001 lecture's figures are these.** McFadden's Table 1 of 2001, 631 subjects, BART
  6.3% (s.e. 2.5%) against 6.2%, bus 14.9% (3.7%) against 12.2%, auto alone 55.8% (11.4%)
  against 59.9%, carpool 22.9% (10.7%) against 21.7%
  ([McFadden 2001](mcfadden-2001-economic-choices.md)), is Table 15A with the two bus and two
  BART alternatives added together. The shares, the 631 and the cell counts agree, and the
  combined standard errors agree if the two parts are treated as independent (√(0.5² + 2.4²) =
  2.45; √(3.4² + 1.4²) = 3.68). [inference]

## What it does not establish

- **A price year.** Costs are in cents and incomes in dollars per year, with no year of prices.
  No price year, deflator or price index of a stated year appears in any of the volume's 19
  files; Part II, Chapter 1 assumes "the price index to be constant and normalized to one".
  [verified, from the search]
- **The interview dates.** The chapter dates its networks, not its surveys. That the
  interviews were in 1972 and 1975 rests on the lecture and the two lines quoted above.
  [inference]
- **That the forecast validates disaggregate logit in general.** One forecast for one new
  mode; the chapter's own reasons for its errors are post hoc.
- **The coefficients of Models 9 and 11 pre-BART.** Table 11 and the other model chapters were
  not read, except as Table 17 repeats Model 11's values in parentheses.

## What else it holds, unread

The rest of Vol. V apart from the chapters recorded in other entries; Train (1977), on the
post-BART sample; Johnson (1976), Vol. II, on the surveys.

## Defects

- **Table 16's headings disagree with the text.** The text compares Models 8, 9 and 12 with
  Model 11; the table heads its columns Model 10 ("Final Model"), 8, 7 and Model 11
  ("naive"). The root mean squared errors match the text's order: 9.53 is Model 11's, as in
  Table 15. [inference]
- **Table 15A's BART-with-auto-access column total** is printed 35.35; its cells sum to 33.35,
  which is the 5.3% printed beneath it. [inference, from the arithmetic]
- **Wrong cross-reference.** A footnote (page 125) puts the formal pre/post-BART test in "Part
  III, Chapter 7"; it is in Part IV, Chapter 5.
- **No chapter author.** Authorship is the volume's.

## Access constraints

Open on Daniel McFadden's site at Berkeley; the index page permits copying "for academic
instructional or research purposes".

## Currency

Report of June 1977, on data from 1972 and 1975. No later re-analysis of the BART forecast was
read.
