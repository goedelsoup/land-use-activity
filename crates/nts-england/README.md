# nts-england

Connector stub. **Declared, not built.**

- **Source:** UK Department for Transport, National Travel Survey statistical tables for England (NTS0501 trips by start time, NTS0502 trips by purpose and start time), published on gov.uk.
- **Feeds:** `activity-pattern`, `activity-type`

Reads the share of trips starting in each hour by purpose, and the hourly trip index by day of week. It returns time-of-day profiles for `activity-pattern` nodes and the purpose categories England classifies, for `activity-type` nodes, each tagged with the jurisdiction `england` and the survey year.

## Retrieval interface

`src/lib.rs` defines the contract: a query type, a record type, and a `Connector` trait whose
`fetch` returns records or an error. Per the crates conventions, the implementation must be
async-capable, cache locally, and fall back to committed fixtures in offline mode. Nothing here
fetches yet. It is a member of the `crates/Cargo.toml` workspace, so CI builds it, though it
has nothing to test.
