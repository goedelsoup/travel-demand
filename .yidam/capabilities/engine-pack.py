"""engine-pack: the corpus's models, parameters and effects, as city-engine reads them.

Writes $YIDAM_OUT/.yidam/computed/engine-pack.json against city-engine's
schema/engine-pack.schema.json (pack_format 1), and
$YIDAM_OUT/.yidam/computed/engine-pack-omissions.yml naming every parameter node and model left
out, with the reason. Standard library only; deterministic for a given input tree.

Two parts, held to one rule:
- Models and parameter sets are generated from the `parameter` class: every parameter node at
  `verified` or `inference` whose unit and distribution the schema can carry, grouped by the
  model it is a parameter-of and by its `parameter_set`.
- source_terms is left out: the corpus holds no emission or forcing term, what a unit of
  activity puts into the environment.
- Model 26W also carries a curated set, its estimation sample's values of its variables, quoted
  from two finding nodes; values whose unit the schema lacks are withheld and listed.
- Effects are curated below, because the corpus states them as prose. Scenarios and fixtures
  are empty: no figure a finding here reports is both in a unit the schema carries and
  something a model in the pack could reproduce.
Every source the pack records, generated or curated, is checked as city-engine's check-spans
checks it: the span appears verbatim in the node file, a text carrying the tier's tag lies
within 600 bytes of it, and no span carries [open]. A curated entry that fails stops the run; a
generated parameter that fails is omitted and listed.

The generated half follows traffic-design's engine-pack capability. The method, and what it
leaves out, is in .yidam/decisions/engine-pack.yml.
"""

import itertools
import json
import os
import re

CORPUS = ".yidam/corpus/"
REACH = 600  # city-engine crates/pack/src/spans.rs TIER_SPAN_REACH, bytes

# Corpus unit → schema unit. The schema's own spellings map to themselves; `dimensionless`, the
# parameter class's word for a pure number, maps to 1; and each other spelling below names its
# schema unit without doubt. Only the pack's `unit` field changes: the value and its span stay
# as the node states them. A unit not here has no SI conversion in the engine, and its
# parameter is omitted rather than converted. McFadden's coefficients, such as per (min per
# 1-way × $/hr), are not in the schema at city-engine 716bb20; Model 26W's are.
UNITS = {u: u for u in ("1", "m", "s", "m/s", "km/h", "m/s^2", "1/m^2", "1/(m*s)", "1/s", "veh",
                        "persons", "%", "ft", "mi", "d", "yr", "degC", "ug/m^3", "dB", "dB/degC",
                        "g/(veh*km)", "min/week", "1/in", "1/ft", "1/yr", "K", "persons/veh", "ln",
                        "index", "count", "thousands", "ln/index", "1/(1000 ft^2 GFA)",
                        "1/(1000 ft^2 GLA)", "1/dwelling", "ft^2", "acre", "min", "h/d", "1/min",
                        "1/(min/mi)", "1/(veh/worker)", "1/(employees/mi^2)",
                        "1/(cents/1000 dollars)", "1/(km/h)", "1/(1000 USD1990)")}
UNITS.update({
    "dimensionless": "1",
    "percent": "%",
    "mile": "mi",
    "days": "d",
    "years": "yr",
    "\u00b0C": "degC",
    "\u00b5g/m3": "ug/m^3", "\u00b5g/m\u00b3": "ug/m^3",  # micro sign
    "\u03bcg/m3": "ug/m^3", "\u03bcg/m\u00b3": "ug/m^3",  # Greek mu, the same prefix
    "dB/\u00b0C": "dB/degC",
    "minutes/week": "min/week",
    # Koppelman and Bhat's Table 9-3, as its parameter nodes spell it.
    "per minute": "1/min",
    "per (minute of out-of-vehicle time per mile)": "1/(min/mi)",
    "per (vehicle per worker)": "1/(veh/worker)",
    "per (employees / square mile)": "1/(employees/mi^2)",
    # Cost over income, both in 1990 money: the schema's unit for a same-year ratio, no year.
    "per (1990 cents per 1000 1990 dollars)": "1/(cents/1000 dollars)",
    "per (1,000's of 1990 dollars)": "1/(1000 USD1990)",
})

# Parameter nodes left out although their unit and span would carry, each with the reason. A
# value its own node reads as a misprint is not handed to an engine until the node settles it:
# an incomplete model is visible to the engine, a wrong coefficient is not.
DENSITY_OPEN = ("its unit, employees per commercial/industrial acre, is stated by the estimation "
                "file's dictionaries [verified], but the schema has no unit for it; per square mile "
                "would need a factor that puts a number in the pack no node states, and the acre is "
                "net land in that use, which no gross density converts to")
WITHHELD = {
    # Bike income came in once the refit of Model 26W settled its misprint at −0.0097 (e6ae762).
    # The density terms stay out for their unit: under the course's printed per square mile an
    # engine would scale them several hundredfold, and nothing would show it.
    **{f"parameter/koppelman-bhat-2006-bay-area-work-nl-employment-density-{alt}.yml": DENSITY_OPEN
       for alt in ("shared-ride-2", "shared-ride-3plus", "transit", "bike", "walk")},
}

# model_family → the levels the model serves. A discrete choice model gives each traveller's
# choice probabilities: run over agents it is micro, enumerated over a zone's travellers macro.
# A tour- or activity-based model is a microsimulation of persons. A four-step model is zonal
# and loads its trips onto the network. An aggregate elasticity is citywide arithmetic.
FIDELITY = {
    "multinomial-logit": ["macro", "micro"],
    "nested-logit": ["macro", "micro"],
    "cross-nested-logit": ["macro", "micro"],
    "mixed-logit": ["macro", "micro"],
    "latent-class": ["macro", "micro"],
    "probit": ["macro", "micro"],
    "tour-based": ["micro"],
    "activity-based": ["micro"],
    "four-step": ["macro", "meso"],
    "aggregate-elasticity": ["macro"],
}

# Parameter names the engine already binds. None yet: every parameter is named from its file
# stem, after the stem it shares with its model.
NAMES = {}

# ── curated ───────────────────────────────────────────────────────────────────

CORDON = "pathway/cordon-charge-trip-reduction.yml"
FARE = "pathway/fare-mode-shift.yml"
INDUCED = "pathway/induced-demand.yml"
SUPPRESSED = "pathway/suppressed-demand.yml"
CAPACITY = "policy-instrument/road-capacity-change.yml"
LONDON = "policy-instrument/london-congestion-charge.yml"
VKT_ELASTICITY = "valuation/vkt-lane-km-elasticity.yml"


def src(node, span, tier_span=None, note=None):
    s = {"node": node, "span": span}
    if tier_span is not None:
        s["tier_span"] = tier_span
    if note is not None:
        s["note"] = note
    return s


# Sets the parameter class does not hold, by model. Model 26W's estimation sample: the values of
# its variables in the data its coefficients were fitted to, read from two finding nodes. They
# are not coefficients, so no parameter node holds them, and every name starts `sample_`. Each
# is quoted in the unit its finding states; one the schema has no unit for is withheld below.
NL26W = "model/koppelman-bhat-2006-bay-area-work-nested-logit.yml"
SAMPLE_WORKERS = "finding/mtc-1990-bay-area-work-sample-workers.yml"
SAMPLE_LOS = "finding/mtc-1990-bay-area-work-sample-level-of-service.yml"
_SR_IVT = "Shared ride 2 takes 5.0 minutes longer in the vehicle than drive alone and shared ride 3+ 7.0,"
_SR_IVT_TAG = "alone's out-of-vehicle time exactly. [verified]"
_BIKE = "Taken trip by trip in kilometres, a bike's median is 17.4 km/h in the vehicle and 15.0 km/h"
_BIKE_TAG = "over in-vehicle and out-of-vehicle time together, the time Model 26W's bike term reads. [verified]"


_DA_COST = "Outside the CBDs drive alone costs 9.19 cents a mile plus 6.2 cents a trip by least squares,"
_DA_COST_YEAR = "Its cents are 1990 cents, as Model 26W's are. [inference]"
_DA_COST_NOTE = ("Drive alone's cost outside the CBDs, by least squares on the file. The value is [verified]; "
                 "that the file's cents are 1990 cents is the finding's [inference], so the parameter is at "
                 "inference. Work zones in the core CBD add about 388 cents a trip and in the non-core about "
                 "26, which the finding reads as parking [inference]; the set does not carry them.")


def sample(name, value, unit, tier, node, span, tier_span=None, note=None):
    return {"name": name, "value": value, "unit": unit, "tier": tier, "source": src(node, span, tier_span, note)}


CURATED_SETS = {
    NL26W: [{
        "id": "mtc-1990-estimation-sample",
        "label": ("MTC 1990 Bay Area work trips: the estimation sample's values of Model 26W's "
                  "variables over its 5,029 workers, each as its finding states it: medians, a mean, a "
                  "share and the file's cost divisor. Typical of the data the coefficients were "
                  "fitted to, not of a city."),
        "parameters": [
            sample("sample_da_ovt", 3.0, "min", "verified", SAMPLE_LOS,
                   "3.0 minutes, mean 3.75 and 2.0 for 40% of workers, rising with the work zone, median 2.0",
                   "4.5 in the non-core and 7.5 in the core, and not with distance. [verified]"),
            sample("sample_sr_ovt", 3.0, "min", "verified", SAMPLE_LOS,
                   "Over all 5,029 workers each shared ride's out-of-vehicle time is a median 3.0 minutes, as",
                   "drive alone's is. [verified]"),
            sample("sample_sr2_extra_ivt", 5.0, "min", "verified", SAMPLE_LOS, _SR_IVT, _SR_IVT_TAG),
            sample("sample_sr3_extra_ivt", 7.0, "min", "verified", SAMPLE_LOS, _SR_IVT, _SR_IVT_TAG),
            sample("sample_sr3_cost_occupancy", 3.5, "persons/veh", "inference", SAMPLE_LOS,
                   "splits a car's cost among 3.5 riders in a shared ride of three or more [inference], where the"),
            sample("sample_sr3_recorded_occupancy", 3.90, "persons/veh", "verified", SAMPLE_LOS,
                   "161 who chose one record a mean of 3.90 and a median of 3 [verified]."),
            sample("sample_cbd_share", 28.9, "%", "verified", SAMPLE_WORKERS,
                   "one, 28.9% in either, the dummy Model 26W's CBD terms read. [verified]"),
            sample("sample_bike_speed", 15.0, "km/h", "verified", SAMPLE_LOS, _BIKE, _BIKE_TAG),
            sample("sample_bike_ivt_speed", 17.4, "km/h", "verified", SAMPLE_LOS, _BIKE, _BIKE_TAG),
            # In the units city-engine's schema carries from cb44e0e6, spelled as the findings
            # state the values, so nothing is converted on the way out.
            sample("sample_income", 55.0, "1000 USD1990", "verified", SAMPLE_WORKERS,
                   "Household income has median 55.0 and mean 58.5 thousand 1990 dollars, 10th and 90th",
                   "percentiles 22.5 and 112.5, coded at fifteen bracket midpoints. [verified]",
                   "Median household income over the 5,029 workers, coded at fifteen bracket midpoints."),
            sample("sample_vehicles_per_worker", 1.00, "veh/worker", "verified", SAMPLE_WORKERS,
                   "has median 1.00 and mean 1.33, 10th and 90th percentiles 0.50 and 2.00;",
                   "none and 47.5% exactly one. [verified]",
                   "Vehicles a worker, the variable the sentence names on the line before; its median."),
            sample("sample_da_cost_per_mile", 9.19, "cents1990/mi", "inference", SAMPLE_LOS,
                   _DA_COST, _DA_COST_YEAR, _DA_COST_NOTE),
            sample("sample_da_cost_per_trip", 6.2, "cents1990/trip", "inference", SAMPLE_LOS,
                   _DA_COST, _DA_COST_YEAR, _DA_COST_NOTE),
        ],
    }],
}

# Values left out of the curated set, each with the reason. Converting would put a number in the
# pack that no node states; a value whose use rests on a unit a node holds open waits for it.
CURATED_WITHHELD = [
    {"set": "mtc-1990-estimation-sample", "node": "finding/mtc-1990-bay-area-work-cbd-zones-against-area-type-rule.yml",
     "value": "MTC's CBD rule: (population + 2.5 × employment) per acre of 100 or more",
     "reason": ("the rule is verified, but it divides by a zone's total acres, and the 1990 file's densities "
                "are per net acre of each use [verified]; so the file cannot show that its core CBD zones meet "
                "the rule, and its non-core CBD dummy is named districts no density selects [inference]; no "
                "tier the corpus holds lets the rule set Model 26W's CBD term, and the schema has no unit for "
                "a count per acre")},
]

# Figures a node holds that the schema has no place for: no field, or no unit, to carry them.
# Each is quoted and checked like any source, so the engine can see what a slot would hold.
UNCARRIED = [
    {"node": "policy-instrument/stockholm-congestion-tax.yml", "beside": "stockholm-charge-cuts-cordon-traffic-2013",
     "value": "222–228 charged days a year, 2008–2013", "tier": "inference",
     "source": src("policy-instrument/stockholm-congestion-tax.yml",
                   "On the calendar that is 222–228 charged days a year for 2008–2013, against 232 in 2026, so",
                   "a charging weekday then was about 1/225 of a year's charges. [inference]"),
     "reason": ("an effect has no field for its cause's days a year; the schema's 1/yr could carry the count "
                "as a range if one were added. The 2006 trial ran 3 January to 31 July and its days are not "
                "counted in the node")},
    {"node": LONDON, "beside": "london-charge-cuts-zone-vkt",
     "value": "249–253 charging days a year, about 250, 2003–2006", "tier": "inference",
     "source": src(LONDON, "rules give 249 charging days in 2005 and 2006, 251 in 2004 and 253 under 2003's rules over",
                   "a full year, so a charging weekday is about 1/250 of a year's charges. [inference]",
                   "TfL states no count; the node counts the calendar under each year's rules."),
     "reason": "an effect has no field for its cause's days a year; the schema's 1/yr could carry it if one were added"},
    {"node": "finding/dft-2017-england-commuting-trips-per-worker-week.yml", "beside": None,
     "value": "5.7 one-way commuting journeys per worker a week, England, 2013/14", "tier": "verified",
     "source": src("finding/dft-2017-england-commuting-trips-per-worker-week.yml",
                   "commuting trips per worker in England fell from 7.1 journeys a",
                   "week in 1988/92 to 5.7 in 2013/14. [verified]",
                   "One-way direct journeys home to usual workplace or back, not days at work."),
     "reason": ("the schema has no unit for journeys per worker a week, and no top-level place for a "
                "finding's value that is neither a model parameter nor an effect")},
]

SCENARIOS = []
FIXTURES = []



def pct(value, basis):
    """A percent change as the node states it: `%`, relative. Nothing is converted."""
    return {"value": value, "unit": "%", "relative": True, "basis": basis}


# A magnitude is given where the node states one in a tagged span the effect quotes, in the
# node's own unit; the fare effect has none, since its prose rounds the elasticities.
EFFECTS = [
    {"id": "stockholm-charge-cuts-cordon-traffic", "cause": "policy-instrument/stockholm-congestion-tax.yml",
     "mechanism": CORDON, "measure": "travel-measure/screenline-traffic.yml",
     "sign": "decrease",
     "magnitude": pct(-21.0, "weekday crossings of the Stockholm charging cordon, 2006 trial "
                             "against 2005 (Eliasson 2014, Table 1)"),
     "tier": "verified",
     "source": src(CORDON, "Weekday cordon crossings fell 21.0% in the 2006 trial",
                   "and by between 18.1% and 21.4% in each year from 2007 to 2012. [verified]",
                   "The trial's short-run effect; see stockholm-charge-cuts-cordon-traffic-2013 "
                   "for the permanent charge's.")},
    {"id": "stockholm-charge-cuts-cordon-traffic-2013", "cause": "policy-instrument/stockholm-congestion-tax.yml",
     "mechanism": CORDON, "measure": "travel-measure/screenline-traffic.yml",
     "sign": "decrease",
     "magnitude": pct(-22.1, "weekday crossings of the Stockholm charging cordon, 2013 against "
                             "2005, seven years after the charge became permanent (Eliasson 2014)"),
     "tier": "verified",
     "source": src(CORDON, "22.1% in 2013, both against 2005,",
                   "and by between 18.1% and 21.4% in each year from 2007 to 2012. [verified]")},
    {"id": "stockholm-charge-raises-transit-patronage", "cause": "policy-instrument/stockholm-congestion-tax.yml",
     "mechanism": CORDON, "measure": "travel-measure/transit-patronage.yml",
     "sign": "increase",
     "magnitude": pct(4.5, "Stockholm public transport passengers with the charges; the midpoint "
                           "of the 'around 4-5%' rise Eliasson 2014 (p.15) states"),
     "tier": "verified",
     "source": src(CORDON, "Public transport passengers rose around 4–5% with the charges. [verified]",
                   note="The source gives a range, around 4-5%; 4.5 is its midpoint, the value "
                        "the pathway's effect list gives.")},
    {"id": "london-charge-cuts-zone-vkt", "cause": LONDON,
     "mechanism": CORDON, "measure": "travel-measure/vehicle-kilometres-travelled.yml",
     "sign": "decrease",
     "magnitude": pct(-15.0, "weekday vehicle-km inside the central London charged zone in "
                             "charging hours, vehicles with four or more wheels, 2003 against "
                             "2002 (TfL 2007)"),
     "tier": "verified",
     "source": src(CORDON, "In London, vehicle-km were measured directly. Inside the charged zone they fell 15% in the",
                   "and were back at the 2002 level by 2006. [verified]",
                   "Vehicle-km inside the charged zone only; on the uncharged boundary road they rose 1%. "
                   "The pathway's effect list gives -15.0% (2003 against 2002).")},
    {"id": "london-charge-cuts-zone-entries", "cause": LONDON,
     "mechanism": CORDON, "measure": "travel-measure/screenline-traffic.yml",
     "sign": "decrease",
     "magnitude": pct(-18.0, "weekday vehicles with four or more wheels entering the central "
                             "London charged zone in charging hours, 2003 against 2002 (TfL 2007)"),
     "tier": "verified",
     "source": src(CORDON, "first year, close to the 18% fall in vehicles entering.",
                   "and were back at the 2002 level by 2006. [verified]",
                   "Vehicles with four or more wheels entering the zone in charging hours; the "
                   "pathway's effect list gives -18.0% (2003 against 2002).")},
    {"id": "fare-rise-cuts-transit-patronage", "cause": "generalized-cost/monetary-cost.yml",
     "mechanism": FARE, "measure": "travel-measure/transit-patronage.yml",
     "sign": "decrease", "tier": "verified",
     "source": src(FARE, "A fare change moves transit patronage in the opposite direction. UK bus patronage falls",
                   "fifteen years. Off-peak riders respond about twice as much as peak riders. [verified]",
                   "The cause is a rise in the fare, the monetary cost of a transit trip. UK bus evidence; "
                   "the pathway's effect list gives elasticities of -0.42 short-run and -1.01 long-run.")},
    {"id": "added-lane-km-raises-vkt", "cause": CAPACITY,
     "mechanism": INDUCED, "measure": "travel-measure/vehicle-kilometres-travelled.yml",
     "sign": "increase",
     "magnitude": {"value": 1.03, "unit": "1", "relative": True,
                   "basis": "elasticity of metropolitan interstate VKT with respect to interstate "
                            "lane-km, ten-year differences by IV, 228 US MSAs, 1983-2003 "
                            "(Duranton & Turner 2011)"},
     "tier": "verified",
     "source": src(VKT_ELASTICITY, "ten-year differences: 1.03 by IV, 1.00 in first differences. [verified]",
                   note="US interstates. On wider road sets the node reports 0.6 to 1.0 on weaker "
                        "identification; whether arterials and lesser roads alone fill at the "
                        "interstate rate is open.")},
    {"id": "roadspace-removal-cuts-screenline-traffic", "cause": CAPACITY,
     "mechanism": SUPPRESSED, "measure": "travel-measure/screenline-traffic.yml",
     "sign": "decrease",
     "magnitude": pct(-10.6, "median of 62 results: change in traffic on the treated road and its "
                             "alternative routes, as a percentage of the treated road's prior "
                             "traffic (Cairns, Atkins & Goodwin 2002)"),
     "tier": "verified",
     "source": src(SUPPRESSED, "results the median reduction was 10.6% and the mean 21.9% of the treated road's prior",
                   "traffic, counting alternative routes. 51 showed a decrease and 11 an increase. [verified]",
                   "The base is the treated road's prior traffic, not the total across a screenline; "
                   "the mean is -21.9% and the range -146.6% to +25.5%.")},
]

# ── the graph ─────────────────────────────────────────────────────────────────


def unescape(s):
    return re.sub(r"\\(.)", lambda m: {"t": "\t", "n": "\n", "r": "\r"}.get(m.group(1), m.group(1)), s)


def read_graph():
    path = os.environ.get("YIDAM_GRAPH")
    if not path:
        raise SystemExit("engine-pack: $YIDAM_GRAPH not set; the step's reads must admit the corpus nodes")
    nodes = {}
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            if line.startswith("#"):
                continue
            f = [unescape(x) for x in line.rstrip("\n").split("\t")]
            if f[0] == "node":
                nodes[short(f[1])] = {"class": f[2], "label": f[3], "props": {}, "links": []}
            elif f[0] == "prop":
                kind, raw = f[3], f[4]
                value = int(raw) if kind == "int" else float(raw) if kind == "float" else raw
                nodes[short(f[1])]["props"][f[2]] = value
            elif f[0] == "link":
                nodes[short(f[1])]["links"].append((f[3], f[4], f[5], f[6] == "true"))
    return nodes


def short(path):
    return path[len(CORPUS):] if path.startswith(CORPUS) else path


_bodies = {}


def body(node):
    if node not in _bodies:
        with open(CORPUS + node, "rb") as fh:
            _bodies[node] = fh.read()
    return _bodies[node]


# ── span checking, as city-engine's check-spans does it ───────────────────────


def positions(haystack, needle):
    out, i = [], haystack.find(needle)
    while i >= 0:
        out.append(i)
        i = haystack.find(needle, i + 1)
    return out


def span_problem(source, tier):
    """None if the source holds; else what is wrong. `tier` None means either tag will do."""
    try:
        text = body(source["node"])
    except FileNotFoundError:
        return f"{source['node']} is not in the input tree"
    span = source["span"]
    governing = source.get("tier_span", span)
    if "[open]" in span or "[open]" in governing:
        return "a span carries [open]"
    at = positions(text, span.encode())
    if not at:
        return f"span not verbatim: {span!r}"
    gov = positions(text, governing.encode())
    if not gov:
        return f"tier_span not verbatim: {governing!r}"
    if not any(abs(s - g) <= REACH for s in at for g in gov):
        return f"tier_span more than {REACH} bytes from its span: {governing!r}"
    tags = [f"[{tier}]"] if tier else ["[verified]", "[inference]"]
    if not any(t in governing for t in tags):
        return f"governing text carries no {' or '.join(tags)}: {governing!r}"
    return None


def cited(pack):
    for m in pack["models"]:
        yield f"{m['node']} formulation", m["formulation"], None
        for s in m["parameter_sets"]:
            for p in s["parameters"]:
                yield from cited_param(f"{m['node']}#{s['id']}/{p['name']}", p)
    for s in pack["scenarios"]:
        for p in s["parameters"]:
            yield from cited_param(f"scenario/{s['id']}/{p['name']}", p)
    for e in pack["effects"]:
        yield f"effect/{e['id']}", e["source"], e["tier"]
    for f in pack["fixtures"]:
        t = f["target"]
        yield f"fixture/{f['id']}/target", t["source"], t["tier"]
        if "band_source" in t:
            yield f"fixture/{f['id']}/band", t["band_source"], t["tier"]
        if "source" in f.get("tolerance", {}):
            yield f"fixture/{f['id']}/tolerance", f["tolerance"]["source"], None


def cited_param(location, p):
    yield location, p["source"], p["tier"]
    if "valid_range" in p:
        yield location + "/valid_range", p["valid_range"]["source"], p["valid_range"]["tier"]


# ── generated: models and parameter sets ──────────────────────────────────────


def raw_line(text, prop):
    """The `prop: value` line of a node's properties block, as the file writes it."""
    m = re.search(rb"^  " + prop.encode() + rb": .*$", text, re.M)
    return m


def value_span(text, props):
    """The verbatim properties text from the first to the last of `props`."""
    found = [raw_line(text, p) for p in props]
    if not all(found):
        return None
    start = min(m.start() for m in found)
    end = max(m.end() for m in found)
    return text[start:end].decode().strip()


def tag_span(text, tier, span):
    """The first line carrying [tier] within reach of the span, cut through the tag. The first,
    because a parameter node's description opens with the sentence that states the value."""
    tag = f"[{tier}]".encode()
    anchor = text.find(span.encode())
    for i in positions(text, tag):
        line_start = text.rfind(b"\n", 0, i) + 1
        if not text[line_start:i].strip():
            line_start = text.rfind(b"\n", 0, line_start - 1) + 1  # a bare tag takes its line before
        cut = text[line_start:i + len(tag)].decode().strip()
        if len(cut) >= 3 and abs(text.find(cut.encode()) - anchor) <= REACH:
            return cut
    return None


def catalog_stem(links):
    for rel, raw, _, _ in links:
        if rel == "cites" and "/catalog/" in raw:
            return os.path.splitext(os.path.basename(raw))[0]
    return None


def set_id_from_catalog(stem):
    """A catalog stem through its year — `weidmann-1993-transporttechnik-…` → `weidmann-1993`."""
    m = re.match(r"^(.*?-(?:19|20)\d\d[a-z]?)(?:-|$)", stem)
    return m.group(1) if m else stem


def slug(text):
    """`Table I` → `table-i`; the signs kept, so `e = +0.02` and `e = −0.02` stay apart."""
    text = text.replace("+", " plus ").replace("−", " minus ")
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def after_shared(stem, model_stem):
    """The stem after the hyphen-separated words it shares with its model's stem, so
    `koppelman-bhat-2006-bay-area-work-nl-motorized-nest-logsum` under
    `koppelman-bhat-2006-bay-area-work-nested-logit` is `nl-motorized-nest-logsum`."""
    words, model_words = stem.split("-"), model_stem.split("-")
    n = 0
    while n < min(len(words), len(model_words)) and words[n] == model_words[n]:
        n += 1
    return "-".join(words[n:]) or stem


def parameter(path, node):
    """(model, set key, set label, entry) or (None, reason)."""
    if path in WITHHELD:
        return None, WITHHELD[path]
    props, links = node["props"], node["links"]
    models = [short(resolved) for rel, _, resolved, ok in links if rel == "parameter-of" and ok]
    if len(models) != 1:
        return None, f"parameter-of resolves to {len(models)} models"
    model = models[0]
    tier = props.get("standing")
    if tier not in ("verified", "inference"):
        return None, f"standing is {tier or 'unstated'}"
    unit = UNITS.get(props.get("unit"))
    if unit is None:
        return None, f"unit {props.get('unit')!r} has no engine unit"
    stem = os.path.splitext(os.path.basename(path))[0]
    model_stem = os.path.splitext(os.path.basename(model))[0]
    name = after_shared(stem, model_stem)
    year = re.search(r"-((?:19|20)\d\d)$", name)
    if year and year.group(1) in str(props.get("parameter_set", "")):
        name = name[:year.start()]  # `tau-2000` in the `2000 body-force` set is its `tau`
    name = NAMES.get(path) or name.replace("-", "_")
    if not re.fullmatch(r"[a-z][a-z0-9_]*", name):
        return None, f"name {name!r} does not fit the schema's pattern"

    dist = props.get("distribution")
    entry = {"name": name, "symbol": props["symbol"]} if "symbol" in props else {"name": name}
    text = body(path)
    if dist == "point" and "value" in props:
        entry["value"] = props["value"]
        span = value_span(text, ["value"])
    elif dist == "normal" and "value" in props and "spread" in props:
        entry["distribution"] = {"kind": "normal", "mean": props["value"], "sd": props["spread"]}
        span = value_span(text, ["value", "spread"])
    elif dist == "uniform" and "lower" in props and "upper" in props:
        entry["distribution"] = {"kind": "uniform", "min": props["lower"], "max": props["upper"]}
        span = value_span(text, ["lower", "upper"])
    elif dist == "swept" and "value" in props and "lower" in props and "upper" in props:
        entry["value"] = props["value"]
        span = value_span(text, ["value"])
    elif dist == "observed-range":
        # A spread across sites or studies is not a draw the source specifies. Exporting it as
        # uniform would state a distribution no node states.
        return None, "observed range, no distribution stated"
    else:
        return None, f"distribution {dist} without the values the schema needs for it"
    if span is None:
        return None, "its values are not on lines of their own"
    governing = tag_span(text, tier, span)
    if governing is None:
        return None, f"no [{tier}] within {REACH} bytes of its value"
    entry.update({"unit": unit, "tier": tier, "source": src(path, span, governing)})
    if dist == "swept":
        range_span = value_span(text, ["lower", "upper"])
        entry["valid_range"] = {"min": props["lower"], "max": props["upper"], "tier": tier,
                                "source": src(path, range_span, tag_span(text, tier, range_span),
                                              "The range the authors swept in simulation, not a calibration.")}
    problem = span_problem(entry["source"], tier)
    if problem is None and "valid_range" in entry:
        problem = span_problem(entry["valid_range"]["source"], tier)
    if problem:
        return None, problem

    named = props.get("parameter_set")
    stem_c = catalog_stem(links)
    if named:
        key, label = slug(named), f"{named} ({stem_c})" if stem_c else named
    elif stem_c:
        key, label = set_id_from_catalog(stem_c), stem_c
    else:
        return None, "no parameter_set and no cited catalog entry to name its set"
    return (model, key, label, named is not None, entry), None


def formulation(model, node):
    text = body(model)
    lines = [l.strip() for l in node["props"].get("formulation", "").splitlines() if l.strip()]
    if not lines:
        return None, "no formulation"
    # The first line, governed by the first tag near it; failing that, the first tagged line,
    # which carries its own tag.
    first = lines[0].split("[open]")[0].strip()
    tagged = []
    for l in lines:
        hits = [l.index(t) + len(t) for t in ("[verified]", "[inference]") if t in l]
        if hits and "[open]" not in l[:min(hits)]:
            tagged.append(l[:min(hits)])
    for cut in tagged:
        s = src(model, first, None if cut == first else cut)
        if span_problem(s, None) is None:
            return s, None
    if tagged and span_problem(src(model, tagged[0]), None) is None:
        return src(model, tagged[0]), None
    return None, "no formulation line carries [verified] or [inference]"


def models(graph, omitted):
    sets = {}  # model → key → {"label", "named", "params": {name: (path, entry)}}
    loose = {}  # model → [(path, entry)] from parameters with no parameter_set
    for path in sorted(p for p, n in graph.items() if n["class"] == "parameter"):
        result, reason = parameter(path, graph[path])
        if result is None:
            omitted["parameters"].append({"node": path, "reason": reason})
            continue
        model, key, label, named, entry = result
        s = sets.setdefault(model, {}).setdefault(key, {"label": label, "named": named, "params": {}})
        if entry["name"] in s["params"]:
            omitted["parameters"].append({"node": path, "reason": f"set {key} already has {entry['name']}"})
            continue
        s["params"][entry["name"]] = (path, entry)
        if not named:
            loose.setdefault(model, []).append((key, path, entry))

    # A parameter with no parameter_set, in a model that has named sets, is common to them.
    for model, items in loose.items():
        named_keys = [k for k, s in sets[model].items() if s["named"]]
        if not named_keys:
            continue
        for key, path, entry in items:
            del sets[model][key]["params"][entry["name"]]
            for k in named_keys:
                if entry["name"] in sets[model][k]["params"]:
                    omitted["parameters"].append({"node": path, "reason": f"set {k} already has {entry['name']}"})
                else:
                    sets[model][k]["params"][entry["name"]] = (path, entry)
        for key in [k for k, s in sets[model].items() if not s["params"]]:
            del sets[model][key]

    out = []
    for model in sorted(set(sets) | set(CURATED_SETS)):
        node = graph.get(model)
        if node is None:
            omitted["models"].append({"node": model, "reason": "not in the input tree"})
            continue
        fidelity = FIDELITY.get(node["props"].get("model_family"))
        if fidelity is None:
            omitted["models"].append({"node": model, "reason": f"model_family {node['props'].get('model_family')!r} has no fidelity"})
            continue
        form, reason = formulation(model, node)
        if form is None:
            omitted["models"].append({"node": model, "reason": reason})
            continue
        parameter_sets = [
            {"id": key, "label": s["label"], "parameters": [e for _, e in s["params"].values()]}
            for key, s in sets.get(model, {}).items()
        ] + CURATED_SETS.get(model, [])
        out.append({"node": model, "label": node["label"], "fidelity": fidelity, "formulation": form,
                    "parameter_sets": parameter_sets})
    exported = {m["node"] for m in out} | {o["node"] for o in omitted["models"]}
    for model in sorted(p for p, n in graph.items() if n["class"] == "model" and p not in exported):
        held = sum(1 for n in graph.values() if n["class"] == "parameter"
                   and any(rel == "parameter-of" and ok and short(r) == model for rel, _, r, ok in n["links"]))
        reason = f"none of its {held} parameter nodes is exported" if held else "no parameter node is parameter-of it"
        omitted["models"].append({"node": model, "reason": reason})
    omitted["models"].sort(key=lambda o: o["node"])
    return out


# ── assembling and checking ───────────────────────────────────────────────────


def check(pack, graph):
    problems = []
    uncarried = ((f"uncarried/{u['node']}", u["source"], u["tier"]) for u in UNCARRIED)
    for location, source, tier in itertools.chain(cited(pack), uncarried):
        problem = span_problem(source, tier)
        if problem:
            problems.append(f"{location} ({source['node']}): {problem}")
    named = {m["node"] for m in pack["models"]}
    for e in pack["effects"]:
        named |= {e["cause"], e["mechanism"], e["measure"], e["source"]["node"]}
    for f in pack["fixtures"]:
        named |= {f["finding"], f["model"]}
    problems += [f"{n}: not a node in the input tree" for n in sorted(named) if n not in graph]
    sets = {m["node"]: {s["id"] for s in m["parameter_sets"]} for m in pack["models"]}
    scenarios = {s["id"] for s in pack["scenarios"]}
    for f in pack["fixtures"]:
        if f["model"] not in sets:
            problems.append(f"fixture {f['id']}: model {f['model']} is not in the pack")
        for s in f["parameter_sets"]:
            if s not in sets.get(f["model"], set()):
                problems.append(f"fixture {f['id']}: {f['model']} has no parameter set {s}")
        if f["scenario"] not in scenarios:
            problems.append(f"fixture {f['id']}: scenario {f['scenario']} is not in the pack")
    ids = [f["id"] for f in pack["fixtures"]]
    problems += [f"fixture id {i} appears twice" for i in sorted(set(ids)) if ids.count(i) > 1]
    for m in pack["models"]:
        for s in m["parameter_sets"]:
            if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", s["id"]):
                problems.append(f"{m['node']}: set id {s['id']!r} does not fit the schema's pattern")
            names = [p["name"] for p in s["parameters"]]
            problems += [f"{m['node']}#{s['id']}: {n} appears twice" for n in sorted(set(names)) if names.count(n) > 1]
            for p in s["parameters"]:
                r = p.get("valid_range")
                if r and "value" in p and not r["min"] <= p["value"] <= r["max"]:
                    problems.append(f"{m['node']}#{s['id']}/{p['name']}: value outside its valid range")
        ids = [s["id"] for s in m["parameter_sets"]]
        problems += [f"{m['node']}: set {i} appears twice" for i in sorted(set(ids)) if ids.count(i) > 1]
    return problems


def yaml_str(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def main():
    graph = read_graph()
    commit = os.environ.get("YIDAM_INPUT_COMMIT", "")
    if not re.fullmatch(r"[0-9a-f]{40}", commit):
        raise SystemExit("engine-pack: $YIDAM_INPUT_COMMIT is not a commit; run this step with `yidam run`")
    omitted = {"parameters": [], "models": []}
    pack = {
        "pack_format": 1,
        "corpus": "travel-demand",
        "corpus_commit": commit,
        "produced_by": {
            "kind": "capability",
            "name": "travel-demand/.yidam/capabilities/engine-pack.py",
            "note": (
                "Models and parameter sets are generated from the parameter class, except Model 26W's "
                "mtc-1990-estimation-sample, its estimation data's values of its variables, which is curated "
                "from two finding nodes; effects are curated in the capability, and there are no scenarios or fixtures yet. Every span is checked "
                "against the corpus at corpus_commit before the pack is written. Omissions are listed in "
                ".yidam/computed/engine-pack-omissions.yml."
            ),
        },
        "models": models(graph, omitted),
        "effects": EFFECTS,
        "scenarios": SCENARIOS,
        "fixtures": FIXTURES,
    }
    problems = check(pack, graph)
    if problems:
        raise SystemExit("engine-pack: refusing to write a pack whose sources do not hold:\n  " + "\n  ".join(problems))

    out = os.path.join(os.environ["YIDAM_OUT"], ".yidam", "computed")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "engine-pack.json"), "w", encoding="utf-8") as fh:
        json.dump(pack, fh, ensure_ascii=False, indent=2)
        fh.write("\n")

    n_params = sum(len(s["parameters"]) for m in pack["models"] for s in m["parameter_sets"])
    lines = [
        "# What engine-pack left out of .yidam/computed/engine-pack.json, and why. Written by",
        "# .yidam/capabilities/engine-pack.py; see .yidam/decisions/engine-pack.yml.",
        f"input_commit: {commit}",
        "exported:",
        f"  models: {len(pack['models'])}",
        f"  parameter_sets: {sum(len(m['parameter_sets']) for m in pack['models'])}",
        f"  parameters: {n_params}",
        f"  scenarios: {len(pack['scenarios'])}",
        f"  fixtures: {len(pack['fixtures'])}",
        f"  effects: {len(pack['effects'])}",
        "models:",
    ]
    lines += [f"  - model: {m['node']}\n    sets: [{', '.join(s['id'] for s in m['parameter_sets'])}]"
              for m in pack["models"]]
    for kind in ("models", "parameters"):
        lines.append(f"omitted_{kind}:" + ("" if omitted[kind] else " []"))
        lines += [f"  - node: {o['node']}\n    reason: {yaml_str(o['reason'])}" for o in omitted[kind]]
    lines.append("withheld_from_curated_sets:" + ("" if CURATED_WITHHELD else " []"))
    lines += [f"  - set: {w['set']}\n    node: {w['node']}\n    value: {yaml_str(w['value'])}\n    reason: {yaml_str(w['reason'])}"
              for w in CURATED_WITHHELD]
    lines.append("not_carried_by_the_schema:" + ("" if UNCARRIED else " []"))
    for u in UNCARRIED:
        lines += [f"  - node: {u['node']}", f"    beside: {u['beside'] or 'null'}",
                  f"    value: {yaml_str(u['value'])}", f"    tier: {u['tier']}",
                  f"    span: {yaml_str(u['source']['span'])}",
                  f"    tier_span: {yaml_str(u['source']['tier_span'])}",
                  f"    reason: {yaml_str(u['reason'])}"]
    with open(os.path.join(out, "engine-pack-omissions.yml"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
