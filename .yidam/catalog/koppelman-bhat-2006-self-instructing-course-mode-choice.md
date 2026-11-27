---
name: Koppelman and Bhat 2006 — A Self Instructing Course in Mode Choice Modeling, Multinomial and Nested Logit Models
description: "A course written for the US Federal Transit Administration that estimates multinomial and nested logit mode choice models on 5,029 San Francisco Bay Area home-to-work trips from MTC's 1990 household travel survey. Of fifteen nesting structures for work trips, Model 26W is the simplest acceptable one: a motorized nest (logsum parameter 0.725) containing a shared-ride nest (0.242), rejecting the MNL at the 0.028 level. A private-automobile nest repeatedly estimates above one (1.46–1.48) and is rejected as inconsistent with utility maximization. For 3,157 shop/other trips, all four single nests are feasible, private automobile among them at 0.231, and the authors name no single preferred structure. Table 9-3 also gives 26W's other coefficients, on cost divided by income (1990 cents per thousand 1990 dollars), total travel time in minutes, in-vehicle plus out-of-vehicle (section 6.2.2), out-of-vehicle time divided by distance, household income in thousands of 1990 dollars, vehicles per worker, a CBD dummy, work-zone employment density and mode constants; its bike income coefficient, −0.0970, is a misprint for −0.0097, as a refit on the course's estimation file shows. Density is labelled employees per square mile, a scale the estimation data show it cannot be. Sections 5.4, 5.6–5.7, 6.2.2–6.2.6, 6.4, 7.1, 8.2.1, 8.4 and 9.1–9.4 and Figure A.3 read."
type: report
obtained: true
retrieved: 2026-10-21
ttl_days: 3650
location:
  - kind: url
    value: https://www.caee.utexas.edu/prof/bhat/COURSES/LM_Draft_060131Final-060630.pdf
    description: the course, dated January 31, 2006, modified June 30, 2006, on Bhat's University of Texas course page (read)
---

# Koppelman and Bhat 2006

## What it is

Frank S. Koppelman and Chandra Bhat, with technical support from Vaneet Sethi, Sriram
Subramanian, Vincent Bernardin and Jian Zhang, *A Self Instructing Course in Mode Choice
Modeling: Multinomial and Nested Logit Models*, prepared for the U.S. Department of
Transportation, Federal Transit Administration. Dated January 31, 2006 and modified June 30,
2006; 249 pages. A teaching text that estimates its models on real regional survey data.

## What was read

From the PDF retrieved 2026-10-19 (1,299,713 bytes, sha256 e735d59e…cd5e), and the same file
retrieved again on 2026-10-21 and 2026-10-26 with the same hash: how mode data are assembled
(section 5.4, pp. 68–69), the work-trip data description and the basic
specification (sections 5.6–5.7, pp. 72–75), the travel-time, decision-maker and trip-context
specifications (sections 6.2.2–6.2.5 and Tables 6-3 to 6-12, pp. 111–127), the refinement to
Model 17W (section 6.2.6 and Table 6-13, pp. 127–129), the chapter summary (section 6.4, p. 137), the shop/other data description (section 7.1, pp. 139–140), the interpretation of the logsum parameter (section 8.2.1, p.
163), statistical testing of nesting structures (section 8.4, pp. 172–173), the nested models for
work trips (sections 9.1–9.2 and Tables 9-1 to 9-5, pp. 175–192), the nested models for
shop/other trips (section 9.3 and Tables 9-6 to 9-9, pp. 192–199), practical issues (section 9.4,
pp. 199–200), the opening of chapter 10 on multiple optima (p. 201) and the LIMDEP command
file (Figure A.3, p. 235). Page numbers are the course's own.

## What it establishes

- **The data** (section 5.6, p. 72). 5,029 home-to-work trips from the San Francisco Bay Area
  Household Travel Survey, conducted by the Metropolitan Transportation Commission in spring
  and fall 1990. Six alternatives: drive alone, shared ride 2, shared ride 3+, transit, bike and
  walk. Level of service from MTC's zone-to-zone skims.
- **Units of the work-trip variables** (Table 5-1, p. 73; sections 5.7 and 6.2.6; Tables 6-13
  and 9-3). Average costs are in 1990 cents; times are in minutes. Travel time and cost are
  generic across the six modes; income is alternative-specific with drive alone as base (p. 74).
  Model 17W divides cost by income, "1990 cents per 1000 1990 $", a change Model 16W makes
  (section 6.2.5). It constrains income to zero for the shared rides and vehicles per worker to
  be equal for the two shared rides, which a likelihood-ratio test against Model 16W does not
  reject (3.8 on 3 degrees of freedom, 0.28).
- **What travel time counts** (section 6.2.2, pp. 111–119; section 6.4, p. 137). Model 5W splits
  the basic model's total travel time into motorized and non-motorized. Model 7W replaces
  motorized in- and out-of-vehicle time with "total travel time (the sum of in-vehicle and
  out-of-vehicle time) and out-of-vehicle time divided by distance" (p. 114, equation 6.5), so a
  minute out of the vehicle costs β1 + β2/distance and a minute in it β1. 7W is adopted as "our
  preferred travel time specification" (p. 119), and every later work model adds to it without
  changing its time terms: 10W–12W add automobile availability to 7W, 13W–15W trip context to
  11W, 16W cost over income to 15W, and 17W constrains 16W. The summary names the terms "total
  travel time for non-motorized modes" and "out-of-vehicle time by distance". Chapter 9 nests
  17W's utilities. So `travel time` in Tables 6-13 and 9-3 is in-vehicle plus out-of-vehicle
  time for every mode, and the distance term is added to it, not substituted. [verified]
  Refitting 17W on the estimation file with total time reproduces Table 6-13 exactly
  ([MTC work data](larch-mtc-work-1990-mode-choice-data.md)). [verified]
- **Where the times come from** (section 5.4, pp. 68–69). Network skims give zone-to-zone
  in-vehicle times; highway out-of-vehicle time is "a nominal value to reflect walk
  access/egress to/from the car"; transit out-of-vehicle time comes from schedules, transfers and
  stop locations; bike and walk times from zone-to-zone distance and an assumed speed.
- **Model 26W's coefficients** (Table 9-3, p. 183), coefficient (t), drive alone the base
  throughout:
  - travel cost by income (1990 cents per 1000 1990 dollars) −0.0336 (−3.3);
  - travel time, motorized modes −0.0149 (−4.4), non-motorized −0.0461 (−8.3), in minutes;
  - out-of-vehicle time by distance (mi.), motorized modes −0.113 (−6.6);
  - household income (1,000's of 1990 dollars): all private vehicle modes 0, transit −0.0040
    (−3.0), bike −0.0970 (−2.2), walk −0.0068 (−2.3);
  - vehicles per worker: shared ride (any) −0.224 (−4.2), transit −0.700 (−5.1), bike −0.742
    (−3.4), walk −0.774 (−5.4);
  - CBD destination dummy: shared ride 2 0.291 (3.5), shared ride 3+ 0.471 (3.7), transit 0.927
    (4.6), bike 0.486 (1.4), walk 0.122 (0.5);
  - work-zone employment density (employees / square mile): shared ride 2 0.0014 (4.4), shared
    ride 3+ 0.0014 (4.4), transit 0.0023 (4.9), bike 0.0015 (1.2), walk 0.0023 (3.0);
  - constants: shared ride 2 −1.23 (−5.4), shared ride 3+ −1.62 (−4.5), transit −0.401 (−2.3),
    bike −1.38 (−3.5), walk 0.337 (0.9).
- **The logsum parameter's range** (section 8.2.1, p. 163). θ between zero and one is
  appropriate for the nested logit; θ = 1 collapses it to the MNL; θ = 0 means perfect
  correlation; θ above one or below zero is "not consistent with the theoretical derivation", and
  the model is rejected. In a multi-level tree, each nest's θ must also lie below the θ of the
  nest above it (pp. 169–171).
- **How the t-statistics are read** (section 8.4, p. 173, equations 8.32–8.33). For a nest
  directly under the root, the reported t-statistic tests θ = 1. For a nest inside another, it
  tests θ equal to the parent nest's θ.
- **The search** (section 9.2, Tables 9-1 to 9-4, pp. 176–187). Fifteen structures built from
  four candidate nests: motorized (drive alone, both shared rides, transit), private automobile
  (drive alone and both shared rides), shared ride, and non-motorized (bike and walk). The base
  is MNL Model 17W, log-likelihood −3444.185.
  - Single nests: motorized 0.723 (t = −2.3 against one), shared ride 0.329 (−5.4) and
    non-motorized 0.766 (−2.1). Private automobile estimates at 1.47 (4.0) and is rejected.
  - Every structure containing a private-automobile nest estimates its parameter above one, or
    above its parent's: 1.46 in Model 23W, 1.48 in 27W, and 0.923 under a motorized 0.532 in 25W.
  - **Model 26W**, motorized containing shared ride: motorized 0.725 (t = −2.0 against one),
    shared ride 0.242 (t = −6.6 against 0.725). Log-likelihood −3440.601; it rejects the MNL
    with χ² = 7.17 on 2 degrees of freedom, significance 0.028.
  - Model 28W adds a non-motorized nest (0.767) and fits slightly better, but does not reject
    26W (χ² = 1.32, significance 0.251).
  - Models 30W and 31W constrain the automobile nest to 0.75 times the motorized nest to impose
    the expected hierarchy. Both fit worse than the MNL; the authors offer them only for
    analysts "convinced it is correct".
- **The choice** (p. 187). Models 26W, 28W, 30W and 31W are all candidates, and "the decision
  about which of these models to use is largely a matter of judgment". 26W "is not rejected by
  any other model and is the simplest structure of this group", and is the one the authors
  analyse further.
- **Elasticities** (Figure 9.6, pp. 190–192). Against the MNL, 26W gives smaller direct and
  cross elasticities for alternatives outside the nests and larger ones inside, largest in the
  lowest nest. The MNL gives "some type of averaged elasticities".
- **The shop/other data** (section 7.1, pp. 139–140). 3,157 home-based shop/other trips from the
  same survey, with eight alternatives defined over the round trip: drive alone, shared ride 2,
  shared ride 3+, shared ride 2+ out or back with drive alone the other way, shared ride 2 one
  way and 3+ the other, transit, bike and walk. Drive alone takes 38.6% and transit 1.2%. The
  shared-ride nest holds all four shared-ride alternatives (footnote 46, p. 175).
- **The shop/other search** (section 9.3, Tables 9-6 to 9-9, pp. 192–199). Base MNL Model 14
  S/O, log-likelihood −4457.235.
  - Single nests (Table 9-6): motorized 0.501 (t = −3.4 against one), private automobile 0.231
    (−7.1), shared ride 0.308 (−6.3) and non-motorized 0.720 (−1.8). All four are feasible;
    the first three reject the MNL (significance 0.005, 0.000, 0.000) and non-motorized does not
    (0.189).
  - Parallel pairs with non-motorized (Table 9-7, Models 19–21 S/O) are feasible but do not
    reject the single nests they extend (significance 0.158–0.224). Model 20 S/O needed "a
    variety of different initial parameters" to converge.
  - Hierarchical pairs (Table 9-8): motorized over private automobile (22 S/O) gives a motorized
    θ of 0.791 not significantly different from one. Motorized over shared ride (23 S/O: 0.563
    and 0.197) and private automobile over shared ride (24 S/O: 0.331 and 0.169) are called
    "excellent".
  - Complex (Table 9-9): Model 25 S/O nests shared ride (0.152) in private automobile (0.304) in
    motorized (0.755, t = −0.9); Model 26 S/O adds non-motorized (0.715) with the others nearly
    unchanged. Neither rejects the best two-nest models at a high level of confidence, and 26 S/O
    does not reject 25 S/O (significance 0.175). They "may still be preferred for their
    potentially more realistic representation", and the motorized θ "can be retained given the
    reasonableness of its value". No single shop/other model is named as preferred.
- **Judgment and multiple optima** (section 9.4, p. 199; p. 201). Infeasible nest parameters are
  common. Whether to drop a structure or constrain its parameter "requires careful judgment
  ... and open reporting". Unlike the MNL, a nested logit's likelihood can have several optima,
  so the estimate can depend on starting values.

## What it does not establish

Nest parameters for any population but 1990 Bay Area residents, or for any purpose but the work
and shop/other trips read here. Which of the four candidate work models is right, or which
shop/other model is: the authors leave both to judgment. Whether the shop/other private-automobile
nest reflects behaviour or the way its alternatives are defined, since four of its five members
share a car for at least one leg. A standard error for any θ. The course prints t-statistics against one or against the
parent θ; a standard error derived from them would be a number the source does not state.

## What else it holds, unread

The MNL theory chapters (1–4), chapter 5 before section 5.4 and beyond p. 75, sections 6.1,
6.2.1 and 6.3, chapter 7 beyond section 7.1, including the shop/other MNL refinement to Model 14 S/O beyond section 7.1; the rest of chapter 10, on multiple optima; and the appendices beyond Figure A.3.

## Defects

- Figure 9.3 (p. 182) labels the motorized–shared-ride tree as Model 25W and the
  motorized–private-auto tree as Model 26W. Table 9-3 and the text give the reverse: 25W is M-P
  and 26W is M-S.
- p. 187: "Model 28W is slightly better than Model 26W but enough to statistically reject it"
  drops a "not". Table 9-4 shows χ² = 1.32, significance 0.251: 28W does not reject 26W.
- Section 9.3 (p. 192) says the four single shop/other nests are "depicted in Figure 9.4"; Figure
  9.4 (p. 185) is the complex work-trip structures.
- Several shop/other nest t-statistics are positive although the estimate lies below the null
  that section 8.4 says is tested: 0.226 (8.1) and 0.703 (1.9) in Model 20 S/O, 0.207 (9.3) in
  Model 22 S/O. What those three test is not stated.
- pp. 195–196 say Models 23 S/O and 24 S/O "strongly reject" the single-nest models. Table 9-8
  gives 24 S/O against its upper nest alone (Model 16 S/O) χ² = 3.60, significance 0.058.
- **Model 26W's bike income coefficient** (Table 9-3, p. 183) is −0.0970 (t = −2.2), where
  Models 17W, 25W and 27W give −0.0086, −0.0091 and −0.0077 with t-statistics of −1.7 to −2.0.
  At that t-statistic its standard error would be about ten times theirs. Table 9-4 (p. 186)
  gives −0.0092 to −0.0107 for Models 28W to 31W, and −0.0102 (−3.0) for 28W, which is 26W with
  a non-motorized nest added. Table 9-5 (p. 188) repeats −0.0970, but it reprints Table 9-3's 26W
  column and is not an independent reading. No printing of the course that gives the right
  value was found. Refitting 26W on the course's estimation file returns −0.009696, with every
  other estimate and the log-likelihood as printed, so −0.0970 is a misprint for −0.0097
  ([MTC work data](larch-mtc-work-1990-mode-choice-data.md)). [verified]
- **Shared-ride employment density in 26W** (Table 9-3) is 0.0014 (4.4) for both shared rides,
  where 17W gives 0.0016 and 0.0023; no constraint is stated for it, as one is for vehicles per
  worker. Models 28W, 30W and 31W (Table 9-4) also print one value for both shared rides. In 26W
  it is neither a constraint nor a misprint: the refit gives two free estimates, 0.001361 and
  0.001393, which both round to 0.0014. Constraining them to one value gives a log-likelihood of
  −3440.629, not the printed −3440.601
  ([MTC work data](larch-mtc-work-1990-mode-choice-data.md)). [verified] Whether 28W, 30W and
  31W constrain them is not known. [open]
- **Income units.** Table 6-13 labels income "1990 dollars"; Table 9-3, with the same 17W
  values, "1,000's of 1990 dollars".
- **The scale of employment density.** Every table from 6-9 (p. 123) to 9-3 labels work-zone
  employment density "employees / square mile" or "Emp/sq. mi.", and the course gives no mean
  or range for it: Table 5-1 summarises times and costs only. The variable the coefficients
  multiply, `WkEmpDen` in the LIMDEP command file (p. 235), has median 24.0, maximum 1,068 and
  a core-CBD mean of 431 in the estimation file, on which 17W reproduces exactly
  ([MTC work data](larch-mtc-work-1990-mode-choice-data.md)). [verified] So the label is not the
  variable's scale: a coefficient of 0.0023 moves utility by 0.0023 per unit of that variable,
  about 1.0 across the core CBD's mean, not 0.0023 per employee a square mile. [inference]
  The course does not state the unit; the file's own data dictionaries do, employment per
  commercial/industrial acre ([data dictionaries](koppelman-bhat-2004-mtc-work-1990-data-dictionaries.md)),
  so the printed label is a mislabel. [verified]
- Table 9-9 labels income in "1000 1989 dollars"; every other table says 1990.
- Each page's header carries the January 31, 2006 date, although the title page says the course
  was modified on June 30, 2006.

## Access constraints

None found: a report prepared for a US federal agency, posted openly on the author's course page.
No licence statement was found in the sections read.

## Currency

The data are from 1990 and the course from 2006. These are illustrative teaching estimates, not
the Bay Area's production model. The course notes that MTC's own BAYCAST-90 model uses seven
alternatives, splitting transit by access mode (p. 72, footnote 18).
