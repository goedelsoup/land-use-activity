//! atus-place-by-hour — calculator. Reads the ATUS public Activity and Respondent files and
//! tabulates, for each clock hour, the weighted share of persons 15+ doing each A-3 major
//! category at each TEWHERE place code.
//!
//! The estimator is the User's Guide's participation rate, Σ fwgtᵢ Iᵢⱼ / Σ fwgtᵢ, with
//! Iᵢⱼ the indicator that respondent i's diary spell covering the instant is in category j
//! (start ≤ t < stop). Categories follow the guide's Appendix H bridge, related travel
//! included. Nothing is used until [`check_a3_2025`] reproduces the published cells.

use std::collections::{BTreeMap, HashMap};
use std::fmt::Write as _;
use std::io::Read;
use std::path::Path;

/// The diary day starts at 4 a.m.; offsets are minutes after it.
const DIARY_START: u32 = 4 * 60;
const DAY: u32 = 24 * 60;

/// The A-3 major categories this calculator tabulates.
#[derive(Debug, Clone, Copy, PartialEq, Eq, PartialOrd, Ord, Hash)]
pub enum Category {
    Working,
    Purchasing,
    Educational,
    Leisure,
    Sleeping,
}

impl Category {
    pub const ALL: [Category; 5] = [
        Category::Working,
        Category::Purchasing,
        Category::Educational,
        Category::Leisure,
        Category::Sleeping,
    ];

    /// The row label A-3 prints.
    pub fn label(self) -> &'static str {
        match self {
            Category::Working => "Working and work-related activities",
            Category::Purchasing => "Purchasing goods and services",
            Category::Educational => "Educational activities",
            Category::Leisure => "Leisure and sports",
            Category::Sleeping => "Sleeping",
        }
    }

    fn key(self) -> &'static str {
        match self {
            Category::Working => "working",
            Category::Purchasing => "purchasing",
            Category::Educational => "educational",
            Category::Leisure => "leisure",
            Category::Sleeping => "sleeping",
        }
    }
}

/// Appendix H, 2008–2019 and 2021–2025 columns. `code` is the six-digit TRCODE.
pub fn category(code: &str) -> Option<Category> {
    let tier1 = code.get(..2)?;
    let tier2 = code.get(..4)?;
    match (tier1, tier2) {
        ("05", _) | (_, "1805") => Some(Category::Working),
        ("07" | "08" | "09", _) | (_, "1001" | "1004" | "1099" | "1807" | "1808" | "1809") => {
            Some(Category::Purchasing)
        }
        _ if matches!(code, "100304" | "100399" | "181001" | "181099") => {
            Some(Category::Purchasing)
        }
        ("06", _) | (_, "1806") => Some(Category::Educational),
        ("12" | "13", _) | (_, "1812" | "1813") => Some(Category::Leisure),
        (_, "0101") => Some(Category::Sleeping),
        _ => None,
    }
}

/// One diary activity.
#[derive(Debug, Clone)]
pub struct Spell {
    /// Minutes after 4 a.m.
    pub start: u32,
    pub stop: u32,
    pub category: Option<Category>,
    /// TEWHERE as the file codes it; -1 where it is not collected.
    pub place: i32,
}

/// One respondent's weight and diary.
#[derive(Debug, Clone)]
pub struct Respondent {
    pub case_id: String,
    pub weight: f64,
    pub spells: Vec<Spell>,
}

/// Reads one member of a zip archive as text.
pub fn read_member(zip_path: &Path, member: &str) -> Result<String, String> {
    let file = std::fs::File::open(zip_path).map_err(|e| format!("{}: {e}", zip_path.display()))?;
    let mut archive =
        zip::ZipArchive::new(file).map_err(|e| format!("{}: {e}", zip_path.display()))?;
    let mut entry = archive
        .by_name(member)
        .map_err(|e| format!("{}: {member}: {e}", zip_path.display()))?;
    let mut text = String::new();
    entry
        .read_to_string(&mut text)
        .map_err(|e| format!("{member}: {e}"))?;
    Ok(text)
}

fn columns<'a>(header: &'a str, names: &[&str]) -> Result<Vec<usize>, String> {
    let cols: Vec<&'a str> = header.trim_end().split(',').collect();
    names
        .iter()
        .map(|n| {
            cols.iter()
                .position(|c| c == n)
                .ok_or_else(|| format!("no column {n}"))
        })
        .collect()
}

/// Minutes after 4 a.m. for an `HH:MM:SS` clock time.
pub fn diary_offset(clock: &str) -> Result<u32, String> {
    let mut parts = clock.split(':');
    let mut next = || -> Result<u32, String> {
        parts
            .next()
            .and_then(|p| p.parse().ok())
            .ok_or_else(|| format!("bad time {clock}"))
    };
    let (h, m) = (next()?, next()?);
    Ok((h * 60 + m + DAY - DIARY_START) % DAY)
}

/// Joins the Respondent file's weights to the Activity file's spells.
pub fn parse(activity_csv: &str, respondent_csv: &str) -> Result<Vec<Respondent>, String> {
    let mut lines = respondent_csv.lines();
    let c = columns(
        lines.next().ok_or("empty respondent file")?,
        &["TUCASEID", "TUFINLWGT"],
    )?;
    let mut respondents = Vec::new();
    let mut index = HashMap::new();
    for line in lines.filter(|l| !l.trim().is_empty()) {
        let f: Vec<&str> = line.trim_end().split(',').collect();
        let weight: f64 = f[c[1]]
            .parse()
            .map_err(|_| format!("bad weight in {line}"))?;
        index.insert(f[c[0]].to_string(), respondents.len());
        respondents.push(Respondent {
            case_id: f[c[0]].to_string(),
            weight,
            spells: Vec::new(),
        });
    }

    let mut lines = activity_csv.lines();
    let c = columns(
        lines.next().ok_or("empty activity file")?,
        &["TUCASEID", "TUSTARTTIM", "TUACTDUR24", "TRCODE", "TEWHERE"],
    )?;
    for line in lines.filter(|l| !l.trim().is_empty()) {
        let f: Vec<&str> = line.trim_end().split(',').collect();
        let &i = index
            .get(f[c[0]])
            .ok_or_else(|| format!("no respondent {}", f[c[0]]))?;
        let start = diary_offset(f[c[1]])?;
        let duration: u32 = f[c[2]]
            .parse()
            .map_err(|_| format!("bad duration in {line}"))?;
        let place: i32 = f[c[4]]
            .parse()
            .map_err(|_| format!("bad TEWHERE in {line}"))?;
        respondents[i].spells.push(Spell {
            start,
            stop: start + duration,
            category: category(f[c[3]]),
            place,
        });
    }
    Ok(respondents)
}

/// Weighted shares at one instant, keyed by (category or none, TEWHERE).
#[derive(Debug, Default)]
pub struct Snapshot {
    pub total_weight: f64,
    pub cells: BTreeMap<(Option<Category>, i32), (f64, u32)>,
}

impl Snapshot {
    /// Percent of persons 15+ in `category` at any place.
    pub fn percent(&self, category: Option<Category>) -> f64 {
        let w: f64 = self
            .cells
            .iter()
            .filter(|((c, _), _)| *c == category)
            .map(|(_, v)| v.0)
            .sum();
        100.0 * w / self.total_weight
    }
}

/// The snapshot at a clock hour (0–23), as A-3 takes it: the spell covering hh:00.
pub fn snapshot(respondents: &[Respondent], hour: u32) -> Snapshot {
    let t = (hour * 60 + DAY - DIARY_START) % DAY;
    let mut s = Snapshot::default();
    for r in respondents {
        s.total_weight += r.weight;
        if let Some(sp) = r.spells.iter().find(|sp| sp.start <= t && t < sp.stop) {
            let cell = s.cells.entry((sp.category, sp.place)).or_default();
            cell.0 += r.weight;
            cell.1 += 1;
        }
    }
    s
}

/// Rounded to one decimal, the precision A-3 publishes.
pub fn tenth(x: f64) -> f64 {
    (x * 10.0).round() / 10.0
}

/// The 2025 A-3 cells catalogued in bls-atus-a3-2025-activities-by-time-of-day: clock hour,
/// then working, purchasing, educational, leisure and sleeping.
pub const A3_2025: [(u32, [f64; 5]); 6] = [
    (8, [22.7, 2.2, 2.8, 11.7, 25.0]),
    (10, [29.6, 6.2, 4.5, 18.8, 7.2]),
    (12, [23.5, 7.2, 4.4, 20.8, 3.5]),
    (15, [27.4, 6.3, 2.7, 30.2, 4.5]),
    (17, [16.1, 6.4, 1.9, 33.9, 3.4]),
    (20, [5.9, 1.8, 1.1, 52.4, 7.6]),
];

/// A published cell the tabulation does not reproduce.
#[derive(Debug, Clone, PartialEq)]
pub struct Mismatch {
    pub hour: u32,
    pub category: Category,
    pub published: f64,
    pub tabulated: f64,
}

/// Compares the tabulation with every catalogued 2025 A-3 cell at one decimal.
pub fn check_a3_2025(respondents: &[Respondent]) -> Vec<Mismatch> {
    let mut out = Vec::new();
    for (hour, row) in A3_2025 {
        let s = snapshot(respondents, hour);
        for (category, published) in Category::ALL.into_iter().zip(row) {
            let tabulated = tenth(s.percent(Some(category)));
            if (tabulated * 10.0).round() != (published * 10.0).round() {
                out.push(Mismatch {
                    hour,
                    category,
                    published,
                    tabulated,
                });
            }
        }
    }
    out
}

/// A clock hour as A-3 labels it.
pub fn hour_label(hour: u32) -> String {
    match hour {
        0 => "12 AM".into(),
        1..=11 => format!("{hour} AM"),
        12 => "12 PM".into(),
        _ => format!("{} PM", hour - 12),
    }
}

/// TEWHERE labels as the data dictionary gives them.
pub fn place_label(code: i32) -> &'static str {
    match code {
        -1 => "not collected (0101xx, 0102xx, 0104xx, 500105, 500106)",
        1 => "respondent's home or yard",
        2 => "respondent's workplace",
        3 => "someone else's home",
        4 => "restaurant or bar",
        5 => "place of worship",
        6 => "grocery store",
        7 => "other store/mall",
        8 => "school",
        9 => "outdoors away from home",
        10 => "library",
        11 => "other place",
        12..=21 | 99 => "a mode of transportation",
        30 => "bank",
        31 => "gym/health club",
        32 => "post office",
        89 => "unspecified place",
        _ => "other value (see the data dictionary)",
    }
}

/// The report written to `.yidam/computed/`: the check, then every hour's splits. If the
/// check fails, the splits are withheld and the mismatches are the report.
pub fn report(respondents: &[Respondent], inputs: &[&str]) -> String {
    let mismatches = check_a3_2025(respondents);
    let mut y = String::new();
    let _ = writeln!(
        y,
        "# Written by crates/atus-place-by-hour. A report, not a signal table: its"
    );
    let _ = writeln!(
        y,
        "# rows are hours, categories and places, none of them corpus nodes."
    );
    let _ = writeln!(
        y,
        "source: .yidam/catalog/bls-atus-2025-microdata-activity-respondent.md"
    );
    // The run receipt digests every input; the report names them.
    let _ = writeln!(y, "inputs: [{}]", inputs.join(", "));
    let _ = writeln!(y, "method: |");
    for line in [
        "Respondents: every record on the 2025 Respondent file, weighted by TUFINLWGT (User's",
        "Guide, chapter 7). Share at a clock hour hh: the sum of weights of respondents whose",
        "diary spell covering hh:00 (start <= hh:00 < start + TUACTDUR24, diary day from",
        "4 a.m.) is in the category, over the sum of all weights, as a percent. Categories:",
        "the User's Guide Appendix H bridge for the A-3 major categories, related travel",
        "included. Places: the spell's own TEWHERE code, ungrouped; travel spells carry mode",
        "codes 12-21 and 99. Percents are rounded to one decimal, as A-3 publishes; `n` is the",
        "unweighted count of respondents in the cell.",
    ] {
        let _ = writeln!(y, "  {line}");
    }
    let _ = writeln!(y, "respondents: {}", respondents.len());
    let _ = writeln!(y, "check:");
    let _ = writeln!(
        y,
        "  against: .yidam/catalog/bls-atus-a3-2025-activities-by-time-of-day.md"
    );
    let _ = writeln!(y, "  cells: {}", A3_2025.len() * Category::ALL.len());
    let _ = writeln!(
        y,
        "  reproduced: {}",
        A3_2025.len() * Category::ALL.len() - mismatches.len()
    );
    if mismatches.is_empty() {
        let _ = writeln!(y, "  mismatches: []");
    } else {
        let _ = writeln!(y, "  mismatches:");
        for m in &mismatches {
            let _ = writeln!(
                y,
                "    - {{hour: \"{}\", category: \"{}\", published: {:.1}, tabulated: {:.1}}}",
                hour_label(m.hour),
                m.category.label(),
                m.published,
                m.tabulated
            );
        }
        let _ = writeln!(
            y,
            "hours: []  # withheld: the check did not reproduce the published table"
        );
        return y;
    }
    let _ = writeln!(y, "places:");
    let mut codes: Vec<i32> = respondents
        .iter()
        .flat_map(|r| r.spells.iter().map(|s| s.place))
        .collect();
    codes.sort_unstable();
    codes.dedup();
    for code in codes {
        let _ = writeln!(y, "  \"{code}\": \"{}\"", place_label(code));
    }
    let _ = writeln!(y, "hours:");
    for hour in 0..24 {
        let s = snapshot(respondents, hour);
        let _ = writeln!(y, "  - hour: \"{}\"", hour_label(hour));
        let groups = Category::ALL.into_iter().map(Some).chain([None]);
        for category in groups {
            let key = category.map_or("other", Category::key);
            let _ = writeln!(y, "    {key}:");
            let _ = writeln!(y, "      percent: {:.1}", tenth(s.percent(category)));
            let _ = writeln!(y, "      by_place:");
            for ((c, place), (w, n)) in &s.cells {
                if *c == category {
                    let _ = writeln!(
                        y,
                        "        \"{place}\": {{percent: {:.1}, n: {n}}}",
                        tenth(100.0 * w / s.total_weight)
                    );
                }
            }
        }
    }
    y
}
