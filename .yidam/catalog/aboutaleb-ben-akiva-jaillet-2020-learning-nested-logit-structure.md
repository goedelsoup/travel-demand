---
name: "Aboutaleb, Ben-Akiva & Jaillet 2020 — Learning Structure in Nested Logit Models (arXiv 2008.08048v1)"
description: "A methods preprint that chooses a nested logit tree by mixed-integer optimization over all trees consistent with utility maximization, rather than by the analyst's prior. Its empirical example is a work-trip mode choice model on 8,936 observations from the 2010 Massachusetts Travel Survey, with six alternatives: walk, bike, car, car pool (2 people), car pool (3+ people) and transit. The tree selected on validation likelihood leaves car pool 2 alone under the root. Car pool 3+ heads a chain of nests that runs through car and transit down to walk and bike. After nests whose scale is not significantly different from their parent's are collapsed, both car pools sit directly under the root, and car, transit, walk and bike form one nest with walk and bike nested inside. No nest joins the two car pool alternatives. The algorithm visited 45 of 2,712 possible trees. Read in full in arXiv version 1, 31 pages."
type: paper
obtained: true
retrieved: 2026-10-21
ttl_days: 365
location:
  - kind: identifier
    value: arXiv:2008.08048
    description: arXiv preprint, version 1, 18 August 2020 (read)
  - kind: url
    value: https://arxiv.org/pdf/2008.08048
    description: PDF of version 1, 31 pages (read in full)
---

# Aboutaleb, Ben-Akiva & Jaillet 2020

## What it is

Youssef M. Aboutaleb, Moshe E. Ben-Akiva and Patrick Jaillet (Massachusetts Institute of
Technology), "Learning Structure in Nested Logit Models", a manuscript submitted to arXiv, pp.
1–31. It is a preprint, not peer reviewed as read. Whether a later arXiv version or a journal
version exists was not checked.

## What was read

arXiv version 1 (2008.08048v1 [stat.ME], 18 August 2020): 31 pages, sha256
b678b444edb08ed57774a5611e1c0fe01712d642d2f8a366c5559cd2760d4cf9. Read in full from extracted
text. Figures 6 and 7 (pp. 25–26), the estimated and comparison trees, were read from page
images, since they did not extract as text.

## What it establishes

- **Method** (sections 2–4; p. 5). The tree is chosen by a mixed-integer nonlinear program, solved by
  a variant of linear outer approximation. Scale parameters are normalized to 1 at the root and
  must not decrease with nesting level, which is the paper's condition for consistency with
  utility maximization (constraint 2.1, after Börsch-Supan 1990).
- **Covariance** (Proposition 2.1, p. 5). The covariance between two alternatives' error terms
  is (π²/6)(1/µ_r² − 1/µ_B²), where µ_B is the scale of the smallest nest holding both. Two
  alternatives whose smallest common nest is the root have uncorrelated errors.
- **Data** (section 5.2, p. 16). The 2010 Massachusetts Travel Survey, a one-weekday activity
  record, with car and transit times and costs from Boston's Central Transportation Planning
  Staff. The model is of work travel mode. The six modes are "Walk, Bike, Car, Car Pool (2
  people), Car Pool (3+ people), and Transit". The sample is 8,936, split 3:1 into training and
  validation (Table 6).
- **Specification** (Table 3, p. 22). Every attribute and characteristic enters with an
  alternative-specific coefficient: travel time, travel cost, transit pass, CBD destination,
  income and gender, plus constants. Walk's are fixed to zero except travel time.
- **The selected tree** (Figure 6 left, p. 25; Table 5, p. 23). Car pool 2 sits alone under the
  root. Nest n1 (scale 1.215, SE 0.150) holds car pool 3+ and nest n2 (1.747, 0.195). n2 holds
  car and nest n3 (1.847, 0.297). n3 holds transit and nest n4 (4.350, 1.659), which holds walk
  and bike. The text: the tree "reveals nonzero correlations between the error terms in the
  utility equations of all the travel modes except for the carpool2 mode" (p. 16).
- **The collapsed tree** (Figure 6 right; p. 16). n1 is not significantly different from the
  root, and n3 not from n2, so both are collapsed. What remains: car pool 2 and car pool 3+
  under the root, and a "Traditional" nest of car, transit and an "Active" nest of walk and
  bike.
- **Fit against intuitive trees** (Table 6, p. 23; Figure 7, p. 26). Negative log-likelihoods
  on the full data: selected tree 7,492; Model A (Active: walk, bike; Auto: car, both car
  pools; transit alone) 7,523; Model B (Shared: transit, both car pools; Unshared: walk, bike,
  car) 7,487; MNL 7,511. On validation the selected tree is best: 1,874, against 1,887, 1,888
  and 1,883.
- **Search** (p. 17). 45 trees were visited of 2,712 non-degenerate trees on six alternatives.

## What it does not establish

- **A shared-ride nest parameter.** No tree estimated puts the two car pools in a nest of
  their own, so the paper gives no estimate comparable with a shared-ride θ. Models A and B
  group them only with other modes.
- **How the car pool alternatives are defined.** The paper does not say whether driver and
  passenger trips, or household and non-household car pools, are pooled within each.
- **That the selected tree is optimal.** The search is a local method visiting 45 trees, and
  the scales of the selected tree are partly not significant, as the authors' own collapse
  shows. [inference]
- **Anything about the Bay Area.** Its data, specification and years differ from
  [Koppelman and Bhat 2006](koppelman-bhat-2006-self-instructing-course-mode-choice.md)'s.

## What else it holds, unread

Nothing; the preprint was read in full. Its Julia code base, the Massachusetts survey and the
CTPS skims, and de Lima et al. (2018), which it cites for the data, were not retrieved.

## Defects

- **"Stated preference" in the abstract.** The abstract calls the empirical data "a stated
  preference survey on modes of transportation". Section 5.2 describes a travel survey in which
  people record the modes they used on a weekday.
- **Model B's full-data fit.** Model B's 7,487 is better than the selected tree's 7,492 on the
  full data. The paper says the selected tree "provides a much superior fit than the rest of the
  models", which holds on validation, not on the full data. [inference]
- **Typos.** "In this we work", "resdiential" (p. 1), "has be made" (p. 16).

## Access constraints

Open on arXiv, with no registration.

## Currency

Preprint of August 2020, on survey data from 2010.
