---
name: "Peer, Knockaert & Verhoef 2015 — Train commuters' scheduling preferences: evidence from a large-scale peak avoidance experiment"
description: "Tinbergen Institute Discussion Paper TI 2015-078/VIII (PDF created June 2015); the full PDF was read. A Dutch rail Spitsmijden experiment, August 2012 to April 2013: annual-pass holders earned €1.5–4.5 per trip on their own origin–destination pair that started outside 6:30–9:00 (outbound) or 16:00–18:30 (return), and a smartphone app recorded their trips by GPS. Among about 1000 participants, peak trips fell 21.76% from the 3-week pre-measurement to the 15–18-week reward period, about the same under high and low rewards, and 10.12% of the drop remained in the 4-week post-measurement. A multinomial logit over timetabled connections, 22,174 trips by 544 participants, values travel time at €15.5/h, an early hour at €6.62 (morning) and €4.95 (evening), and a late hour at €5.56 and €3.99, against preferred times stated in a survey; crowding and unreliability are not significant. Participants were 1.2% of those invited and more flexible than non-participants, and almost half dropped out. Sections 1–6, Tables 1–10 and the references read."
type: report
obtained: true
retrieved: 2026-10-20
ttl_days: 365
location:
  - kind: url
    value: https://papers.tinbergen.nl/15078.pdf
    description: Tinbergen Institute Discussion Paper TI 2015-078/VIII (read)
---

# Peer, Knockaert & Verhoef 2015

## What it is

Stefanie Peer, Jasper Knockaert and Erik T. Verhoef, "Train commuters' scheduling preferences:
evidence from a large-scale peak avoidance experiment", Tinbergen Institute Discussion Paper TI
2015-078/VIII. A working paper, not peer reviewed as read; whether it was later published was
not checked. It was funded in part by the Dutch Ministry of Infrastructure and the Environment.

It is the rail counterpart of the road experiment in
[Peer et al. 2014](peer-et-al-2014-long-run-short-run-scheduling-spitsmijden.md), by three of
the same authors. Its reference list gives that paper as International Economic Review 56(1),
2015, 303–323; that was not checked against the journal.

## What was read

The PDF from the Tinbergen Institute, 34 pages, 402,540 bytes, sha256 3fbd4d4b…4b51, created 25
June 2015, from extracted text: sections 1–6, Tables 1–10, the footnotes and the references.
Figure 1 was read only from its labels. The version carries no date on its pages.

## What it establishes

- **Design** (section 2.1, Table 1). August 2012 to April 2013. Holders of an annual rail pass
  registered one origin–destination pair. Over 22–25 weeks they had 3 weeks of pre-measurement,
  15–18 weeks of reward and 4 weeks of post-measurement. In the reward weeks a weekday trip on
  that pair starting outside the morning peak (6:30–9:00, outbound) or the evening peak
  (16:00–18:30, return) earned €1.5–2.5 (up to 25 km), €2.5–3.5 (26–40 km) or €2.5–4.5 (over
  40 km), with high and low levels each assigned at random for half the reward period. Working
  from home or using another mode earned nothing. A smartphone app recorded trips by GPS; six
  weekly logbooks and three surveys were also required.
- **Who took part** (sections 2.2 and 3, Tables 2–4). 86,065 pass holders were invited by email
  and 1009 took part, 1.2%. Compared with 489 surveyed non-participants they had more
  university degrees (42.5% against 25.4%), more often said they could leave home or work
  earlier or later than usual, and more often already travelled outside the peak. 467 completed
  every survey and logbook. Those who dropped out had shorter, lower-reward trips and travelled
  in the peak more before the experiment.
- **Measurement** (sections 4.1–4.2, Table 5). 47,215 weekday commute trips by 1009
  participants were identified from the GPS data. Against logbook entries the median absolute
  difference was 3.68 minutes at departure and 3.20 at arrival. Only 19% of participants said
  all their trips had been registered correctly.
- **Peak share** (section 4.3, Tables 6–7). Trips per participant-week stayed at about 3.8. The
  morning and evening peak shares of trips sum to 69.5% before, 53.4% during the reward and 62.5%
  after. Peak trips fell 21.76% during the reward period (22.60% under the high reward, 20.95%
  under the low) and 10.12% in the post-measurement against the pre-measurement; the conclusion
  gives 11.12% for the latter. The drop was largest on Fridays and showed no clear pattern by
  distance class.
- **Choice model** (section 5, Tables 8–10). Each trip is a choice among the timetabled
  connections on the participant's pair in the same peak, collected from the operator's app in
  December 2013. Schedule delay is measured from the arrival time (morning) or departure time
  (evening) the participant stated in the initial survey as preferred if they could travel
  "unconstrained by a timetable, comfortably and without any unexpected delays". Exclusions for
  inconsistent app use, missing preferences, poor timetable matches, few logbook entries and
  winter-timetable days leave 22,174 trips by 544 participants. Multinomial logit with
  robust standard errors grouped by participant:

  | Attribute | €/h, MNL (s.e.) |
  |---|---|
  | Travel time | 15.5 (3.3) |
  | Early, morning | 6.62 (0.86) |
  | Late, morning | 5.56 (0.65) |
  | Early, evening | 4.95 (0.64) |
  | Late, evening | 3.99 (0.56) |
  | Transfer | €2.77 each (0.56) |

  Expected crowding above 90% occupancy and a more than 5% chance of a delay over 10 minutes are
  not significant. The authors note that travel time is above the official Dutch value for rail
  commuting, €11.5/h, and suggest early above late "may capture" time-of-day preferences the
  model does not include (section 5.6).
- **Heterogeneity** (section 5.6, Table 9). In a three-class latent class model, the class
  of 34% has late above early in the morning (€15.8 against €12.6/h); in the 42% class the
  reward coefficient is not significant, so its values cannot be read; the 24% class has
  values of €1.3–4.2/h for schedule delay.

## What it does not establish

- **Values for rail commuters in general.** The authors say the sample "is not representative
  for train commuters in general due to self-selection and dropout decisions", and expect the
  22% drop in peak trips to be biased upwards.
- **A penalty against an official work start or a lateness dummy.** The reference is a stated
  preferred time, and no fixed penalty for being late is estimated.
- **The value of crowding or reliability.** Both are insignificant, but are attributes fixed per
  connection over the experiment, taken from the operator's app in December 2013 or modelled
  from logbook delays, with little variation; the authors list these as possible reasons.
- **A change in the network's peak load.** Shares are of participants' own trips.

## What else it holds, unread

Nothing in the paper was left unread except the content of Figure 1. The 2009 rail experiment
and the scientific report of the road experiment it cites were not retrieved.

## Defects

- **Two figures for the persistent drop.** Table 6 gives a 10.12% decrease in peak trips in the
  post-measurement; the conclusion says 11.12% (section 6).
- **Distance classes overlap in Table 4.** Table 1 has 26–40 km; Table 4 has 25–40 km.

## Access constraints

Open on the Tinbergen Institute site.

## Currency

Experiment August 2012 to April 2013; timetable and crowding data December 2013. Discussion paper
of 2015.
