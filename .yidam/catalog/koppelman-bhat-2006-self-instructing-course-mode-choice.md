---
name: Koppelman and Bhat 2006 — A Self Instructing Course in Mode Choice Modeling, Multinomial and Nested Logit Models
description: "A course written for the US Federal Transit Administration that estimates multinomial and nested logit mode choice models on 5,029 San Francisco Bay Area home-to-work trips from MTC's 1990 household travel survey. Of fifteen nesting structures for work trips, Model 26W is the simplest acceptable one: a motorized nest (logsum parameter 0.725) containing a shared-ride nest (0.242), rejecting the MNL at the 0.028 level. A private-automobile nest repeatedly estimates above one (1.46–1.48) and is rejected as inconsistent with utility maximization. Sections 8.2.1, 8.4 and 9.1–9.2, 9.4 read."
type: report
obtained: true
retrieved: 2026-10-19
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

From the PDF retrieved 2026-10-19 (1,299,713 bytes, sha256 e735d59e…cd5e): the work-trip data
description (section 5.6, p. 72), the interpretation of the logsum parameter (section 8.2.1, p.
163), statistical testing of nesting structures (section 8.4, pp. 172–173), the nested models for
work trips (sections 9.1–9.2 and Tables 9-1 to 9-5, pp. 175–192), practical issues (section 9.4,
pp. 199–200) and the opening of chapter 10 on multiple optima (p. 201). Page numbers are the
course's own.

## What it establishes

- **The data** (section 5.6, p. 72). 5,029 home-to-work trips from the San Francisco Bay Area
  Household Travel Survey, conducted by the Metropolitan Transportation Commission in spring
  and fall 1990. Six alternatives: drive alone, shared ride 2, shared ride 3+, transit, bike and
  walk. Level of service from MTC's zone-to-zone skims.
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
- **Judgment and multiple optima** (section 9.4, p. 199; p. 201). Infeasible nest parameters are
  common. Whether to drop a structure or constrain its parameter "requires careful judgment
  ... and open reporting". Unlike the MNL, a nested logit's likelihood can have several optima,
  so the estimate can depend on starting values.

## What it does not establish

Nest parameters for any population but 1990 Bay Area commuters, or for any purpose but the
work trip read here. Which of the four candidate work models is right: the authors leave that to
judgment. A standard error for any θ. The course prints t-statistics against one or against the
parent θ; a standard error derived from them would be a number the source does not state.

## What else it holds, unread

The MNL theory and specification chapters (1–7), including the work model refinement to Model
17W and the shop/other models; section 9.3, the shop/other nested models, where all four single
nests are valid; the rest of chapter 10, on multiple optima; and the appendices.

## Defects

- Figure 9.3 (p. 182) labels the motorized–shared-ride tree as Model 25W and the
  motorized–private-auto tree as Model 26W. Table 9-3 and the text give the reverse: 25W is M-P
  and 26W is M-S.
- p. 187: "Model 28W is slightly better than Model 26W but enough to statistically reject it"
  drops a "not". Table 9-4 shows χ² = 1.32, significance 0.251: 28W does not reject 26W.
- Each page's header carries the January 31, 2006 date, although the title page says the course
  was modified on June 30, 2006.

## Access constraints

None found: a report prepared for a US federal agency, posted openly on the author's course page.
No licence statement was found in the sections read.

## Currency

The data are from 1990 and the course from 2006. These are illustrative teaching estimates, not
the Bay Area's production model. The course notes that MTC's own BAYCAST-90 model uses seven
alternatives, splitting transit by access mode (p. 72, footnote 18).
