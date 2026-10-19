# atus

Connector stub. **Declared, not built.**

- **Source:** US Bureau of Labor Statistics, American Time Use Survey: annual results tables (bls.gov/tus) and the multi-year activity-by-time-of-day tables (Table A-3). bls.gov refuses scripted requests, so retrieval is out of band and committed as fixtures.
- **Feeds:** `activity-type`, `activity-pattern`

Reads the share of the population engaged in an activity in each hour of the day, and average hours per day by activity, split by weekday and weekend-and-holiday. It returns hourly profiles for `activity-pattern` nodes (as `{hour, value, unit, source}` entries) and per-activity totals for `activity-type` nodes, each tagged with the survey years and the day-type `context`.

## Retrieval interface

`src/lib.rs` defines the contract: a query type, a record type, and a `Connector` trait whose
`fetch` returns records or an error. Per the crates conventions, the implementation must be
async-capable, cache locally, and fall back to committed fixtures in offline mode. Nothing here
fetches yet. It is a member of the `crates/Cargo.toml` workspace, so CI builds it, though it
has nothing to test.
