//! atus — connector stub. Source: BLS American Time Use Survey tables (US).
//! Feeds: activity-type, activity-pattern. Declared, not built.

/// What to tabulate.
#[derive(Debug, Clone)]
pub struct AtusQuery {
    pub table: String,
    pub years: String,
    pub activity: String,
    pub day_type: Option<String>,
}

/// One published cell as the source yields it, before it becomes a corpus node.
#[derive(Debug, Clone)]
pub struct AtusRecord {
    pub table: String,
    pub years: String,
    pub activity: String,
    pub day_type: Option<String>,
    pub hour: Option<u8>,
    pub value: f64,
    pub unit: String,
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
    fn fetch(&self, query: &AtusQuery) -> Result<Vec<AtusRecord>, FetchError>;
}
