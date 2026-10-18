# travel-survey

Connector stub. **Declared, not built.**

- **Source:** national household travel survey microdata. US National Household Travel
  Survey (nhts.ornl.gov) and Great Britain National Travel Survey (UK Data Service).
- **Feeds:** `finding`, `travel-measure`

Reads trip-diary microdata: per trip, its purpose, mode, distance, duration and start time,
weighted to the population. It returns tabulations by segment, such as mode share, trip
length and trips per person, as candidate `finding` nodes observing a `travel-measure` and
tagged with the survey's jurisdiction and year. A tabulation is an observation, not a model
run, so it can enter as a finding.

## Retrieval interface

`src/lib.rs` defines the contract: a query type, a record type, and a `Connector` trait whose
`fetch` returns records or an error. Per the crates conventions, the implementation must be
async-capable, cache locally, and fall back to committed fixtures in offline mode. Nothing here
fetches yet. There is no `crates/Cargo.toml` workspace, so CI does not build this crate.
