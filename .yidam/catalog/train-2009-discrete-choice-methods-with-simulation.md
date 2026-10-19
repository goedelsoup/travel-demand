---
name: Train 2009 — Discrete Choice Methods with Simulation, 2nd edition
description: "Kenneth Train's graduate text on discrete choice models. Chapter 3 shows that logit's independence from irrelevant alternatives forces proportional substitution: a change in one alternative's attribute moves every other alternative's probability by the same percentage. Chapter 4 derives the nested logit: IIA holds within a nest but not across nests, the log-sum coefficient λ_k measures independence within nest k (1 − λ_k indicates correlation), λ_k = 1 for all nests reduces it to logit, and λ_k in (0, 1] is consistent with utility maximization for all data. The probability factors into an upper logit over nests, carrying λ_k times the inclusive value, and a lower logit within the nest whose coefficients are divided by λ_k. Sections 3.3.2 and 4.1–4.4 read."
type: document
obtained: true
retrieved: 2026-10-19
ttl_days: 3650
location:
  - kind: url
    value: https://eml.berkeley.edu/books/choice2.html
    description: the author's page, with the book as chapter PDFs (Cambridge University Press, 2009; ISBN 978-0-521-74738-7 paperback, 978-0-521-76655-5 hardback)
  - kind: url
    value: https://eml.berkeley.edu/books/choice2nd/Ch04_p76-96.pdf
    description: chapter 4, GEV, pp. 76–96 (read through p. 89)
  - kind: url
    value: https://eml.berkeley.edu/books/choice2nd/Ch03_p34-75.pdf
    description: chapter 3, Logit, pp. 34–75 (section 3.3.2 read)
---

# Train 2009

## What it is

Kenneth E. Train, *Discrete Choice Methods with Simulation*, second edition, Cambridge University
Press, 2009. A graduate textbook covering logit, generalized extreme value (GEV) models, probit,
mixed logit and simulation-based estimation. Train places the nested logit within the GEV family
and gives his own derivations, citing Daly and Zachary (1978), McFadden (1978) and Williams
(1977) for its consistency with utility maximization and Ben-Akiva (1973) for the inclusive value.

## What was read

From the chapter PDFs retrieved 2026-10-19 (chapter 4 sha256 3a7a9dbd…eb1e; chapter 3 sha256
bc3506b5…6c9f): section 3.3.2, substitution patterns and IIA (pp. 45–49), and chapter 4 from the
introduction through the opening of section 4.4 on overlapping nests (pp. 76–89). Page numbers
are the book's own.

## What it establishes

- **IIA and proportional substitution** (pp. 45–47). In a logit the ratio of two alternatives'
  probabilities is exp(V_i − V_k), whatever other alternatives exist. Equivalently, the
  cross-elasticity of P_i with respect to an attribute of j is −β_z z_j P_j, the same for every
  i: "an improvement in one alternative draws proportionately from the other alternatives". The
  red-bus–blue-bus example gives logit shares of 1/3 each where 1/2, 1/4, 1/4 is expected. Train
  calls it "rather stark and unlikely to be encountered in the real world", but says the same
  misprediction arises whenever a new alternative is similar to an existing one, such as an
  express bus on a line that already has regular bus service.
- **When IIA is not a defect** (pp. 48–49, 76). IIA can be "the natural outcome of a
  well-specified model that captures all sources of correlation over alternatives into
  representative utility". Where it holds, a model can be estimated consistently on a subset of
  alternatives, or on only the alternatives the researcher cares about.
- **The nested logit's substitution pattern** (pp. 77–80). Alternatives are partitioned into
  nests. For two alternatives in the same nest, the ratio of probabilities is independent of all
  other alternatives: IIA holds within each nest. Across nests it does not; the ratio depends on
  the other alternatives in the two nests, but not on alternatives in any third nest, which Train
  calls "independence from irrelevant nests". His worked example is a commute between auto
  alone, carpool, bus and rail, nested as auto and transit (Table 4.1, Figure 4.1).
- **The formula and its parameter** (pp. 79–81, equations 4.1–4.2). Unobserved utility follows
  a GEV distribution whose marginals are each extreme value but which is correlated within
  nests and uncorrelated across them. The choice probability for i in nest B_k is
  P_i = e^(V_i/λ_k) (Σ_{j∈B_k} e^(V_j/λ_k))^(λ_k − 1) / Σ_ℓ (Σ_{j∈B_ℓ} e^(V_j/λ_ℓ))^λ_ℓ.
  λ_k "is a measure of the degree of independence"; 1 − λ_k "can be used as an indication of
  correlation", though McFadden notes the correlation is more complex than that. λ_k = 1 for all
  nests gives standard logit, so a likelihood ratio test of that constraint tests logit against
  nested logit.
- **The admissible range** (p. 81). λ_k between zero and one is consistent with utility
  maximization for all values of the explanatory variables. Above one it is consistent only for
  some range. A negative λ_k is inconsistent and implies that improving an alternative can lower
  its probability. λ_k may differ by nest, may be constrained equal, and may be made a positive
  function of traveller characteristics (Bhat's λ = exp(αz)).
- **Decomposition into two logits** (pp. 81–84, equations 4.3–4.5). With utility split into a
  nest-level part W_k and an alternative-level part Y_j, P_i = P(i | B_k) · P(B_k). The lower
  model is a logit over the nest with coefficients divided by λ_k. The upper model is a logit over
  nests in W_k + λ_k I_k, where the inclusive value I_k is the log of the lower model's
  denominator and λ_k I_k is the expected utility from choosing within the nest. Models that do
  not divide by λ_k in the lower model, such as STATA's nlogit, are inconsistent with utility
  maximization when any coefficient, such as cost, is common across nests.
- **Estimation** (pp. 84–85). Simultaneous maximum likelihood is consistent and efficient.
  Sequential "bottom-up" estimation is consistent but not efficient, biases the upper model's
  standard errors downward, and gives separate estimates of shared parameters; Train sees little
  reason to use it.
- **Three levels and overlapping nests** (pp. 86–89). Nests can be split into subnests, each
  with its own parameter, consistent for all data when both lie between zero and one. Each
  alternative belongs to only one nest, which is sometimes inappropriate: carpool shares
  unobserved traits with auto alone and also with bus and rail. Cross-nested, paired
  combinatorial and generalized nested logits let an alternative sit in several nests.

## What it does not establish

Any estimated value of λ for travel mode choice. Train's tables are illustrations, not data.
Which nesting structure fits any population: the tree is the analyst's hypothesis, to be tested.

## What else it holds, unread

The remainder of chapter 3 (derivation, scale, consumer surplus, elasticities, estimation on
subsets), section 4.4 onward (paired combinatorial and generalized nested logit, the general GEV
class), probit (chapter 5), mixed logit (chapter 6) and the simulation and Bayesian chapters.

## Defects

None found in the sections read. The author's errata file (eml.berkeley.edu/books/errata.pdf)
could not be read: its text extracts as unencoded glyphs.

## Access constraints

Copyright Cambridge University Press. The author's site makes the PDFs "available for use by
individuals for their personal research and study"; any other use needs the publisher's written
consent. This entry paraphrases and quotes briefly.

## Currency

Second edition, 2009. The theory read is settled; the software remarks (STATA, NLOGIT) date
from then.
