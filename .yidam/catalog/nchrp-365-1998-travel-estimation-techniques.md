---
name: NCHRP Report 365 — Travel Estimation Techniques for Urban Planning (TRB 1998)
description: "The Transportation Research Board's handbook of default four-step parameters for urban areas without local data. Table 14 gives gamma-function friction factor coefficients F = a·t^b·e^(c·t) for home-based work (b = −0.020, c = −0.123), home-based other (−1.285, −0.094) and non-home-based trips (−1.332, −0.100), with t in minutes, from calibrated models for smaller urban areas. Table 13 gives terminal times by area type. Chapter 2 defines area type as a rough measure of land-use intensity from population and employment density, in about five classes from CBD to rural, with no thresholds. Chapter 1 says the accepted procedure starts from free-flow times and iterates congested times from assignment back into distribution and mode choice until the trip tables stop changing. Its gravity model, Equation 4-1, is production-constrained, and the trip table is then balanced, usually by the Fratar method, until its row and column totals match each zone's productions and attractions, so the distribution it describes is doubly constrained by procedure. Chapters 1 and 2 in part, chapter 4's trip-distribution section (pp. 36–44) and its case study (p. 46) read."
type: report
obtained: true
retrieved: 2026-11-11
ttl_days: 365
location:
  - kind: url
    value: https://onlinepubs.trb.org/onlinepubs/nchrp/nchrp_rpt_365.pdf
    description: TRB's own copy of the report (read in part)
---

# NCHRP Report 365

## What it is

William A. Martin and Nancy A. McGuckin, *Travel Estimation Techniques for Urban Planning*,
National Cooperative Highway Research Program Report 365, Transportation Research Board,
National Academy Press, 1998. A handbook of transferable parameters and procedures for each
step of the four-step model, meant for areas that lack local survey data. It updates NCHRP
Report 187 (1978). It was later superseded by NCHRP Report 716 (2012), which could not be
retrieved as a file here.

## What was read

The PDF retrieved 2026-11-11 from onlinepubs.trb.org (180 pages, 14,221,088 bytes, sha256
f875f5cc…e8af8), by its extracted text, with Table 14 and the trip-length equation checked
against the page images. Read: chapter 1's account of iterating the model steps (pp. 6–7),
chapter 2's definition of area type (p. 13), and chapter 4's trip-distribution section on
terminal times, average trip length and friction factors (pp. 39–41: Tables 13 and 14,
Equation 4-2, Figure 6). Read again 2026-11-27, from the same file as the Wayback Machine
holds it (TRB's server reset every connection; same sha256), by its text layer with every
quotation checked against the page image: chapter 4's account of the gravity model and of
creating trip tables (pp. 36–38 and 43–44: Equation 4-1, Figure 5) and its case study (p. 46).
The rest was not read: trip generation, mode choice, time of day, assignment, and Table 15's
friction factor values.

## What it establishes

- **The gamma deterrence function** (Equation 4-2, Table 14, p. 41). F_ij = a × t_ij^b ×
  e^(c × t_ij), with t_ij the travel time in minutes between zones i and j; "a" is a scaling
  factor that may be omitted, and b and c "should in most cases be negative". [verified]
  Table 14 "Gamma function coefficients for friction factors":

  | Purpose | a | b | c |
  |---|---|---|---|
  | Home-based work | 28,507 | −0.020 | −0.123 |
  | Home-based other | 139,173 | −1.285 | −0.094 |
  | Non-home-based | 219,113 | −1.332 | −0.100 |

  They are drawn from "several calibrated models for smaller urban areas" (Figure 6); for
  impedances of 1 to 60 minutes they give the factors of Table 15. [verified]
- **The gravity model's form** (Equation 4-1, pp. 37–38). T_ij = P_i × (A_j F_ij K_ij /
  Σ_k A_k F_ik K_ik), with P_i the productions of zone i, A_j the attractions of zone j, F_ij
  the friction factor and K_ij "an optional trip-distribution adjustment factor for
  interchanges between zone i and zone j". [verified] The formula holds each zone's
  productions and not its attractions. [verified]
- **Balancing to both ends** (pp. 43–44). Under "Creation of trip tables": the distribution
  "includes iterations to balance the matrices to ensure that the total attractions and
  productions (row and column totals) match the total productions and attractions in each
  zone", and "The most common way to balance the zonal productions and attractions is the
  Fratar method." [verified] The case study (p. 46) set "the balanced productions and
  attractions by trip purpose" as "the row and column control totals" and applied the Fratar
  method so that they matched. [verified] The report never says singly or doubly constrained;
  the second constraint is a balancing step after the formula, not adjusted attractions inside
  it. [verified] The two give the same table where the balancing converges, as biproportional
  fitting of a production-constrained table to both margins is the doubly constrained gravity
  model's solution. [inference]
- **Terminal times** (Table 13, p. 40). Minutes added at each trip end by area type: CBD 5,
  CBD fringe 4, urban 3, suburban 2, rural 1. [verified]
- **Average work trip length** (p. 40). "15 to 20 minutes in smaller communities, up to as
  much as 25 to 30 minutes in large metropolitan areas". Average HBW trip length (minutes) =
  5.0 + 0.10 × √(Land Area) of the urbanized area. [verified] The unit of the land area is not
  stated on the page. [open] The San Francisco MSA averages 24 minutes for HBW trips and 14 for
  other purposes (p. 41). [verified]
- **Area type** (chapter 2, p. 13). "A method of classifying small geographic areas by a rough
  measure of land use intensity, primarily based on population and employment density"; models
  "use approximately five area type codes representing: CBD, CBD fringe (or outlying business
  district), urban, suburban, and rural". [verified] No density threshold is given. [verified]
- **Feedback** (chapter 1, pp. 6–7). "The accepted procedure is to make an initial estimate of
  zone-to-zone travel times (often taken as uncongested or free-flow travel times in the
  initial estimation of the trip tables) and then iterate the revised travel times produced
  after the trip tables are assigned to the networks. This procedure is repeated until there
  are few or no observed changes in the resultant trip tables. At this point the tables are
  considered to be in equilibrium with the travel times." The first of its common iteration
  procedures is "Congested highway travel times and costs resulting from traffic assignment
  iterated back into the trip-distribution and mode-choice models". It cites Harvey and Deakin
  calling the lack of iteration the most significant weakness of practice. [verified]

## What it does not establish

- **That the coefficients fit any one city.** They are composites from smaller US urban areas
  of the 1980s and 1990s; the report offers them for use where no local data exist, not as
  measured values.
- **A density threshold for any area type.** Only the classes and the variables they rest on.
- **A dispersion for route choice, or any assignment parameter** in the pages read.

## Access constraints

Free from TRB's online publications server. No licence statement was read.

## Currency

Published 1998. Superseded by NCHRP Report 716 (2012), not read; its friction factors and area
types may differ.
