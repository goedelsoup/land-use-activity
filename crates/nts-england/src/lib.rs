//! nts-england — connector stub. Source: DfT National Travel Survey tables (England).
//! Feeds: activity-pattern, activity-type. Declared, not built.

/// What to tabulate.
#[derive(Debug, Clone)]
pub struct NtsEnglandQuery {
    pub table: String,
    pub year: u16,
    pub purpose: Option<String>,
    pub day_of_week: Option<String>,
}

/// One published cell as the source yields it, before it becomes a corpus node.
#[derive(Debug, Clone)]
pub struct NtsEnglandRecord {
    pub table: String,
    pub year: u16,
    pub purpose: Option<String>,
    pub day_of_week: Option<String>,
    pub start_hour: u8,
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
    fn fetch(&self, query: &NtsEnglandQuery) -> Result<Vec<NtsEnglandRecord>, FetchError>;
}
