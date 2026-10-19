# nhts

Connector stub. **Declared, not built.**

- **Source:** US Federal Highway Administration, National Household Travel Survey: the summary-of-travel-trends reports and the public-use trip files (nhts.ornl.gov).
- **Feeds:** `activity-pattern`, `trip-generation-rate`

Reads person trips by purpose and by start hour, weighted to the population. It returns time-of-day profiles for `activity-pattern` nodes and per-person trip rates by purpose. These are the household-side counterpart to the site-side `trip-generation-rate` nodes, and they qualify those rates rather than replacing them. Trip purpose and tours belong to travel-demand, so this connector reads purpose only to place an activity in time.

## Retrieval interface

`src/lib.rs` defines the contract: a query type, a record type, and a `Connector` trait whose
`fetch` returns records or an error. Per the crates conventions, the implementation must be
async-capable, cache locally, and fall back to committed fixtures in offline mode. Nothing here
fetches yet. It is a member of the `crates/Cargo.toml` workspace, so CI builds it, though it
has nothing to test.
