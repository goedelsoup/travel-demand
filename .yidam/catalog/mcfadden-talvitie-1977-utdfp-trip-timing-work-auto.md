---
name: "McFadden, Talvitie & Associates 1977 — The trip timing decision for travel to work by automobile (UTDFP Final Report Vol. V, Part III, Chapter 3)"
description: "Chapter 3 of Part III of Demand Model Estimation and Validation, Urban Travel Demand Forecasting Project Phase 1 Final Report Series Vol. V (Institute of Transportation Studies, University of California, June 1977); the chapter was read in full from a re-typeset PDF of 2000, with the volume's title pages and contents. For Bay Area auto commuters in the pre-BART UTDFP sample with a fixed official work start, a logit over twelve five-minute arrival intervals from 40 minutes early to 15 minutes late trades on-vehicle time y(T) against minutes early before the official start, E, and the probability of arriving late, L(T), computed from a normal travel-time distribution whose spread grows with congestion. For 158 drive-alone commuters starting 6–10 a.m. the coefficients are −0.127 (t 1.70), −0.0782 (t 8.37) and −2.72 (t 8.12), so a congestion minute weighs 1.6 early minutes; for 135 shared-ride commuters congestion time is consistent with zero. Eleven Bay Bridge commuters give a ratio of 4.4. The mean shift in drive-alone arrival per unit proportional rise in congestion time is −0.46 minutes, and a 25% rise moves the arrival distribution by under half a percentage point. The authors call the model an empirical fit rather than a utility-maximizing choice model. No author of the chapter is named."
type: report
obtained: true
retrieved: 2026-10-20
ttl_days: 365
location:
  - kind: url
    value: https://eml.berkeley.edu/wp/utdfp/vol5/iii-3.pdf
    description: Part III, Chapter 3, pages 201–221, re-typeset PDF created 26 April 2000 (read)
  - kind: url
    value: https://elsa.berkeley.edu/wp/utdfp/vol5/front.pdf
    description: Title pages, contents, acknowledgements and executive summary of Vol. V (title pages, contents and acknowledgements read)
  - kind: url
    value: https://eml.berkeley.edu/~mcfadden/utdfp5.html
    description: Index page of Vol. V on Daniel McFadden's site, with the permission notice
  - kind: url
    value: https://trid.trb.org/view/69873
    description: TRID record of the volume
---

# McFadden, Talvitie & Associates 1977, Vol. V, Part III, Chapter 3

## What it is

"The Trip Timing Decision for Travel to Work by Automobile", Chapter 3 of Part III of *Demand
Model Estimation and Validation*, by Daniel McFadden, Antti P. Talvitie and Associates, Urban
Travel Demand Forecasting Project Phase 1 Final Report Series, Vol. V, Institute of
Transportation Studies, University of California, June 1977. The index page gives the report
number UCB-ITS-SR-77-9. The title page lists Stephen Cosslett, Ibrahim Hasan, Michael Johnson,
Fred A. Reid and Kenneth Train as associates; the chapter itself names no author. The work was
funded by the National Science Foundation (RANN) and the Alfred P. Sloan Foundation.

A project report, not peer reviewed as read. It is not Small 1982, and whether Small 1982 used
the same UTDFP data was not checked.

## What was read

The chapter PDF, 21 pages, 131,401 bytes, sha256 a1f42aa7…fba3, created 26 April 2000 from a
word-processor file, read in full from extracted text: the introduction, data, model
formulation, estimation, effects of congestion and the bottleneck section, with Tables 32–35.
Figure 7 was read only from references to it in the text. From the volume's front matter
(75,833 bytes, sha256 6e03a9ca…fe92), the title pages, contents and acknowledgements were read.

## What it establishes

- **Sample** (pages 204–205). From the standard 991-case UTDFP sample, cases were removed for
  missing data, a usual mode other than the car, an unspecified type of car trip, no fixed
  work start, or a usual arrival outside a one-hour window around the official start: 360
  remain, 210 driving alone and 150 sharing rides. Estimates use those starting work between
  6 and 10 a.m.: 158 drive-alone and 135 shared-ride. The chapter says the sample "is not, in
  fact, a random sample of commuters" (page 214).
- **Variables** (pages 204–206). Usual arrival time T0 and official work start T1 come from the
  original surveys. On-vehicle time y(T) comes from a congestion-corrected network program
  using floating-car times (Reid, Reinke and Small 1975, not read), cubic-interpolated between
  four computed points, plus five minutes to park and walk. E is minutes early before T1. L(T)
  is the probability of arriving late, taking travel time as normal with mean y(T) and standard
  deviation 0.2[y(T) − y(0)], with y(0) the off-peak time. For subjects who could arrive some
  minutes late "without it mattering very much", lateness is counted from that later time;
  subjects with more than 15 such minutes were excluded. E is still counted from T1.
- **Model** (pages 207–210). U(T) = −αy(T) − βE − γL(T), as a logit over twelve five-minute
  intervals with midpoints from 40 minutes early to 15 minutes late, estimated with QUAIL.
  Because the independence of the intervals is unrealistic, the authors say it "should perhaps
  be regarded as an empirical fit rather than as a utility-maximizing choice model".
- **Estimates** (page 211, Tables 32–33), t-statistics in brackets:

  | Group | y | E | L | LRI | Cases |
  |---|---|---|---|---|---|
  | Drive-alone | −0.127 (1.70) | −0.0782 (8.37) | −2.72 (8.12) | 0.150 | 158 |
  | Shared-ride | 0.00466 (0.077) | −0.0548 (6.25) | −2.61 (6.69) | 0.107 | 135 |
  | Bay Bridge drive-alone | −0.582 (2.15) | −0.132 (2.22) | −4.16 (2.19) | 0.222 | 11 |

  The ratio of congestion time to early time, α/β, is 1.6 for drive-alone commuters and 4.4 for
  the Bay Bridge group; the ratio of the E and L coefficients "has not changed appreciably".
  The authors read the difference as a sign that the disutility of congestion is nonlinear,
  while warning that eleven cases may make the latter estimates unreliable.
- **Variants** (pages 211–212). Spread constants of 1 and 0.5 change the coefficients by
  10–20%; six ten-minute intervals change them by under 10% for drive-alone; the slope of the
  travel-time curve is consistent with zero; a dummy for the official-start interval is
  significant and improves fit. Dropping L in favour of a linear term for minutes between the
  official and the latest start gives likelihood ratio indices of 0.05 or less.
- **Response to congestion** (pages 214–217, Tables 34–35). Raising congestion time 25% moves
  the drive-alone cumulative arrival distribution by under half a percentage point at any
  time. Rates of shift, the mean change per unit proportional rise in congestion time: start time −2.91 minutes (drive-alone) and −4.45 (shared-ride),
  arrival −0.46 and −0.088. "Elasticities" of start time −0.177 and −0.243, of arrival −0.024
  and −0.0059. Congestion adds 16.2% and 24.3% to on-vehicle time. The authors attribute the
  small shift to how few subjects faced much congestion; most had less than five minutes of
  peak delay (page 202).
- **Bottleneck** (pages 218–221). In a deterministic queue with a common deadline and the
  simpler model without L, queuing delay is triangular and rises at 1/(ρ − 1). A "typical"
  maximum rate of increase of about 0.3 at bottlenecks such as the Caldecott Tunnel and the Bay
  Bridge implies ρ ≈ 4.3, close to the Bay Bridge 4.4, which the authors take to suggest "the
  utility model is not entirely unrealistic". In a worked example (capacity 10,000 vehicles an
  hour, 5000 peak travellers, ρ = 2), a 20% capacity increase cuts average travel time by 2.5
  minutes at fixed demand but by 1.25 once travellers reschedule, while the gain in utility
  rises from 2.5 to 5 schedule-delay minutes. "Further details of these results will be
  presented elsewhere" (page 218).

## What it does not establish

- **A value of a late minute.** Lateness enters only as a probability, so the model gives a
  penalty for being late at all, not a per-minute late value.
- **Money values.** No cost enters the model, so only ratios between its terms are identified.
- **Values for commuters in general.** The sample is cut to car commuters with fixed starts
  and usual arrivals near them, and is not random.
- **When the data were collected.** The chapter does not date the survey.
- **Anything about transit.** A preliminary check for bus commuters, mentioned on page 203,
  found no association between trip timing and bus reliability; no estimates are given.

## What else it holds, unread

The rest of Vol. V (Parts I–IV, including validation of the pre-BART mode-choice models) and
the executive summary were not read. Reid, Reinke and Small 1975 and Small 1976, which the
chapter cites for travel times and queuing, were not retrieved.

## Defects

- **No chapter author.** The chapter carries no byline; authorship is the volume's.
- **Garbled symbols.** The 2000 re-typeset renders some operators and primes incorrectly in the
  extracted text (for example "ρ / α/β" for ρ ≡ α/β, and the slope y′(T) as "y (T)").
- **Congestion time and travel time are used for the same variable.** Table 32 calls y "the
  congestion time" while equation (2) uses on-vehicle time y(T); in a logit the two differ by
  a constant per subject and give the same estimates, which is an inference.

## Access constraints

Open on Daniel McFadden's site at Berkeley; the index page permits copying "for academic
instructional or research purposes".

## Currency

Report of June 1977; the survey date is not given in what was read.
