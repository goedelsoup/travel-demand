//! travel-survey — connector stub. Source: national household travel survey microdata (US NHTS, UK NTS).
//! Feeds: finding, travel-measure. Declared, not built.

/// What to tabulate.
#[derive(Debug, Clone)]
pub struct SurveyQuery {
    pub survey: String,
    pub year: u16,
    pub measure: String,
    pub segment_by: Option<String>,
}

/// One weighted tabulation as the survey yields it, before it becomes a corpus node.
#[derive(Debug, Clone)]
pub struct SurveyRecord {
    pub survey: String,
    pub year: u16,
    pub jurisdiction: String,
    pub measure: String,
    pub segment: Option<String>,
    pub category: String,
    pub value: f64,
    pub unit: String,
    pub unweighted_n: u64,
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
    fn fetch(&self, query: &SurveyQuery) -> Result<Vec<SurveyRecord>, FetchError>;
}
