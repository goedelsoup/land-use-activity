//! nhts — connector stub. Source: FHWA National Household Travel Survey (US).
//! Feeds: activity-pattern, trip-generation-rate. Declared, not built.

/// What to tabulate.
#[derive(Debug, Clone)]
pub struct NhtsQuery {
    pub year: u16,
    pub table: String,
    pub purpose: Option<String>,
    pub day_type: Option<String>,
}

/// One published cell as the source yields it, before it becomes a corpus node.
#[derive(Debug, Clone)]
pub struct NhtsRecord {
    pub year: u16,
    pub table: String,
    pub purpose: Option<String>,
    pub start_hour: Option<u8>,
    pub value: f64,
    pub unit: String,
    pub unweighted_n: Option<u64>,
}

/// Retrieval failed, or the connector is running offline with no fixture for the query.
#[derive(Debug)]
pub enum FetchError {
    Unavailable(String),
    NoFixture,
    NotImplemented,
}

/// The retrieval interface every implementation of this connector provides.
pub trait Connector {
    fn fetch(&self, query: &NhtsQuery) -> Result<Vec<NhtsRecord>, FetchError>;
}
