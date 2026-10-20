---
name: "Peer, Verhoef, Knockaert, Koster & Tseng 2014 — Long-run vs. short-run perspectives on consumer scheduling: evidence from a revealed-preference experiment among peak-hour road commuters"
description: "Tinbergen Institute Discussion Paper TI 2011-181/3, version of February 2014; the full PDF was read. Revealed-preference arrival-time choices of 371 Dutch car commuters in the Spitsmijden reward experiment on the A12 Gouda–Zoetermeer link, September to mid-December 2009, with door-to-door travel times. A long-run model explains each driver's usual weekday arrival time against a preferred arrival time stated in a questionnaire; a short-run model explains each day's arrival against that usual time. In the long run travel time is valued at €29.46/h, an early hour at €9.17 and a late hour at €7.05; in the short run €5.20 (not significant), €21.62 and €20.22. All three long-run–short-run differences are significant. So against a stated preferred time, early and late cost about a third and a quarter of travel time; against the day-to-day routine, both cost about four times travel time and late is not dearer than early. Participants volunteered and earn above the Dutch average. Sections 1–5, Tables 1–5 and the references read."
type: report
obtained: true
retrieved: 2026-10-20
ttl_days: 365
location:
  - kind: url
    value: https://papers.tinbergen.nl/11181.pdf
    description: Tinbergen Institute Discussion Paper TI 2011-181/3, version of February 2014 (read)
  - kind: url
    value: https://econpapers.repec.org/RePEc:dgr:uvatin:20110181
    description: RePEc record of the discussion paper
---

# Peer et al. 2014

## What it is

Stefanie Peer, Erik Verhoef, Jasper Knockaert, Paul Koster and Yin-Yen Tseng, "Long-Run vs.
Short-Run Perspectives on Consumer Scheduling: Evidence from a Revealed-Preference Experiment
among Peak-Hour Road Commuters", Tinbergen Institute Discussion Paper TI 2011-181/3. A working
paper, not peer reviewed as read. That a version was later published in International Economic
Review comes from a search result and was not checked.

The data come from the second Spitsmijden experiment (Gouda–Zoetermeer, 2008–2009), not the
first one (Zoetermeer–The Hague, 2006) that
[Rouwendal, Verhoef & Knockaert 2010](rouwendal-verhoef-knockaert-2010-rewards-vs-charges.md)
summarises.

## What was read

The PDF from the Tinbergen Institute, 34 pages, 517,851 bytes, sha256 89c672e5…e588, from
extracted text: sections 1–5, Tables 1–5, the footnotes and the references. Figures were read
only from their extracted labels.

## What it establishes

- **Setting** (section 3.1). Participants earned €4 a day for not driving a 9.21 km A12 link
  between two cameras during 6:30–9:30 a.m. The experiment ran from November 2008 to December
  2009 with about 5000 participants, almost 3000 of them from more than 15,000 regular users
  invited and the rest from lease-car companies, an earlier experiment or self-application:
  "voluntary and not random". Cameras record passages of the link; door-to-door travel times
  are approximated per driver, day and time of day by a geographically weighted regression
  fitted to GPS data (Peer et al. 2013, not read).
- **Sample** (sections 3.1–3.3, Table 1). September to mid-December 2009, 75 working days,
  371 drivers, limited to those the GPS-based model covers. A driver's long-run preferred arrival time (LRPAT) is stated in a questionnaire
  as the preferred arrival time without congestion; drivers who stated one before 6:30 or after
  9:30 were dropped. The short-run preferred arrival time (SRPAT) is the driver's median
  observed arrival on that weekday. The long-run model has 1158 choices of SRPAT; the short-run
  model 5965 daily arrivals that differ from the SRPAT.
- **Models** (section 2). Multinomial logit over 15-minute arrival slots, with reward, expected
  travel time, minutes early and minutes late as attributes and panel sandwich standard errors.
  In the short run expected travel time weights the day's actual travel time by θ against the
  weekday average. There is no fixed penalty for being late at all.
- **Main estimates** (section 4.1, Table 2), valued through the €4 reward:

  | Model | Travel time €/h | Early €/h | Late €/h | Fit |
  |---|---|---|---|---|
  | Long run (usual arrival against stated preferred time) | 29.46 (t 4.14) | 9.17 (t 4.70) | 7.05 (t 4.73) | pseudo-R² 0.17 |
  | Short run (daily arrival against usual arrival) | 5.20 (t 1.30) | 21.62 (t 5.60) | 20.22 (t 5.66) | pseudo-R² 0.36, θ 0.43 |

  Long-run and short-run values differ with t of 2.97 for travel time, 2.83 for early and 3.35
  for late. The authors read this as travel-time gains being "exploited better in the long run
  through the adaptation of routines, while scheduling constraints are more binding in the
  short run when routines are fixed" (section 5). An auxiliary model finds that moving away
  from the routine towards the stated preferred time is also costly, so the routine, not the
  stated time, anchors day-to-day schedule delay (section 4.1).
- **Robustness** (section 4.2, Tables 3–5). The pattern holds with θ fixed at 1, with weights
  against the uneven spread of routines, for early and late stated preferred times separately,
  for participants most like non-participants by propensity score, and in two-class latent
  class models, though there some drivers' long-run and short-run schedule-delay values do not
  differ significantly. The independence of irrelevant alternatives is rejected for the
  short-run model. With constants for very early slots, early and late short-run values become
  similar; the authors attribute early above late to time-of-day preferences (section 4.2.1).
  Imputing the cost of travel-time variability takes about half the long-run travel-time
  value, leaving €13.45/h, still above the short-run value (section 4.2.2).
- **Heterogeneity** (section 4.2.3). Almost no socio-economic interactions are significant.
  Participants are more educated, more often start work before 7:30 or after 8:30, and less
  often say they cannot shift their start than invited non-participants (84 survey answers).

## What it does not establish

- **Values for drivers in general.** The authors say the paper does not aim at
  representative values; participants volunteered, were all frequent peak users of one link
  and have above-average incomes.
- **A penalty against an official work start.** The long-run reference is a stated preference
  "without congestion", not a contracted start time, and no lateness dummy is estimated.
- **Values in units of travel time that can be compared directly with Small 1982.** The ratios
  of early and late to travel time follow from the table, but the long-run travel-time value
  may include reliability (section 4.2.2) and the short-run one is not significant. That is an
  inference.
- **The value of reliability.** It could not be estimated in the long-run model.

## What else it holds, unread

Figure 1 (travel times by weekday, LRPAT against SRPAT, and their histograms) was read only from
its axis labels. The companion study of train commuters by Peer, Knockaert and Verhoef (TI
2015-078) was downloaded but not read.

## Defects

- **Number and date disagree.** The cover carries the 2011 number and the title page is dated
  February 2014.
- **A typo in the sample description.** "These restrictions leave use with Z = 371 drivers"
  (section 3.1).

## Access constraints

Open on the Tinbergen Institute site. The journal version was not retrieved.

## Currency

Data September–December 2009. Discussion paper first issued 2011; this version February 2014.
