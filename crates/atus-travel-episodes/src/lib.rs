//! atus-travel-episodes — calculator. Reads the ATUS 2017 and 2022 Activity and Respondent
//! files and tabulates the weighted mean number of travel episodes (tier-1 code 18) per
//! person 15+ per diary day, with its work and purchasing parts, for each year.
//!
//! The estimator is the User's Guide's weighted mean, Σ fwgtᵢ xᵢ / Σ fwgtᵢ, with TUFINLWGT,
//! the weight the guide prescribes for both years. Categories are the Appendix H bridge of
//! [`atus_place_by_hour::category`]. Nothing is used until [`check_table1`] reproduces the
//! same year's published Table 1 cells for purchasing and working, both of which include
//! related travel.

use std::collections::HashMap;
use std::fmt::Write as _;

use atus_place_by_hour::{category, Category, DayType};

pub use atus_place_by_hour::read_member;

/// One respondent's diary day, reduced to what this calculator counts.
#[derive(Debug, Clone, Default)]
pub struct Day {
    pub weight: f64,
    pub day: Option<DayType>,
    /// Travel episodes: activities whose TRCODE begins 18.
    pub episodes: u32,
    /// Travel episodes coded 1805, travel related to work.
    pub work_episodes: u32,
    /// Travel episodes in Appendix H's purchasing category.
    pub purchasing_episodes: u32,
    pub travel_minutes: u32,
    /// Minutes in each Table 1 category, related travel included.
    pub working_minutes: u32,
    pub purchasing_minutes: u32,
}

fn columns(header: &str, names: &[&str]) -> Result<Vec<usize>, String> {
    let cols: Vec<&str> = header.trim_end().split(',').collect();
    names
        .iter()
        .map(|n| {
            cols.iter()
                .position(|c| c == n)
                .ok_or_else(|| format!("no column {n}"))
        })
        .collect()
}

/// Joins the Respondent file's weights and day types to the Activity file's travel counts.
pub fn parse(activity_csv: &str, respondent_csv: &str) -> Result<Vec<Day>, String> {
    let mut lines = respondent_csv.lines();
    let c = columns(
        lines.next().ok_or("empty respondent file")?,
        &["TUCASEID", "TUFINLWGT", "TUDIARYDAY", "TRHOLIDAY"],
    )?;
    let mut days = Vec::new();
    let mut index = HashMap::new();
    for line in lines.filter(|l| !l.trim().is_empty()) {
        let f: Vec<&str> = line.trim_end().split(',').collect();
        let get = |i: usize| f.get(c[i]).copied().ok_or("short respondent row");
        let weight: f64 = get(1)?.parse().map_err(|_| "bad TUFINLWGT")?;
        let diary: u8 = get(2)?.parse().map_err(|_| "bad TUDIARYDAY")?;
        let holiday = get(3)? == "1";
        index.insert(get(0)?.to_string(), days.len());
        days.push(Day {
            weight,
            day: Some(DayType::of(diary, holiday)),
            ..Day::default()
        });
    }
    let mut lines = activity_csv.lines();
    let c = columns(
        lines.next().ok_or("empty activity file")?,
        &["TUCASEID", "TUACTDUR24", "TRCODE"],
    )?;
    for line in lines.filter(|l| !l.trim().is_empty()) {
        let f: Vec<&str> = line.trim_end().split(',').collect();
        let get = |i: usize| f.get(c[i]).copied().ok_or("short activity row");
        let Some(&i) = index.get(get(0)?) else {
            return Err(format!("activity for unknown case {}", get(0)?));
        };
        let minutes: u32 = get(1)?.parse().map_err(|_| "bad TUACTDUR24")?;
        let code = get(2)?;
        let d = &mut days[i];
        let cat = category(code);
        match cat {
            Some(Category::Working) => d.working_minutes += minutes,
            Some(Category::Purchasing) => d.purchasing_minutes += minutes,
            _ => {}
        }
        if code.starts_with("18") {
            d.episodes += 1;
            d.travel_minutes += minutes;
            if code.starts_with("1805") {
                d.work_episodes += 1;
            }
            if cat == Some(Category::Purchasing) {
                d.purchasing_episodes += 1;
            }
        }
    }
    Ok(days)
}

fn on(days: &[Day], day: Option<DayType>) -> impl Iterator<Item = &Day> {
    days.iter().filter(move |d| day.is_none() || d.day == day)
}

/// Weighted mean of `x` over the respondents of a day type (`None`: all days).
pub fn mean(days: &[Day], day: Option<DayType>, x: impl Fn(&Day) -> f64) -> f64 {
    let (num, den) =
        on(days, day).fold((0.0, 0.0), |(n, w), d| (n + d.weight * x(d), w + d.weight));
    num / den
}

/// Standard error of the weighted mean of `x`, by Kish's effective sample size
/// (Σw)² / Σw². An approximation: the replicate weights are not read.
pub fn kish_se(days: &[Day], day: Option<DayType>, x: impl Fn(&Day) -> f64) -> f64 {
    let m = mean(days, day, &x);
    let (w, w2, v) = on(days, day).fold((0.0, 0.0, 0.0), |(w, w2, v), d| {
        (
            w + d.weight,
            w2 + d.weight * d.weight,
            v + d.weight * (x(d) - m).powi(2),
        )
    });
    (v / w / (w * w / w2)).sqrt()
}

/// Table 1's three Total-column measures for one category: average hours per day, percent
/// engaged per day, and hours per day for those engaged.
pub fn table1(days: &[Day], minutes: impl Fn(&Day) -> u32) -> [f64; 3] {
    let all: f64 = days.iter().map(|d| d.weight).sum();
    let engaged: f64 = days
        .iter()
        .filter(|d| minutes(d) > 0)
        .map(|d| d.weight)
        .sum();
    let total: f64 = days.iter().map(|d| d.weight * f64::from(minutes(d))).sum();
    [
        total / all / 60.0,
        100.0 * engaged / all,
        total / engaged / 60.0,
    ]
}

/// The catalogued Table 1 cells, by year: purchasing then working, each as hours per day,
/// percent engaged and hours for those engaged.
pub const TABLE1: [(u16, [[f64; 3]; 2]); 2] = [
    (2017, [[0.72, 43.8, 1.64], [3.59, 43.6, 8.21]]),
    (2022, [[0.66, 39.1, 1.70], [3.50, 43.7, 8.01]]),
];

const MEASURES: [&str; 3] = ["hours_per_day", "percent_engaged", "hours_if_engaged"];
const DECIMALS: [i32; 3] = [2, 1, 2];

#[derive(Debug, Clone, PartialEq)]
pub struct Mismatch {
    pub year: u16,
    pub category: &'static str,
    pub measure: &'static str,
    pub published: f64,
    pub tabulated: f64,
}

fn round(x: f64, decimals: i32) -> f64 {
    let s = 10f64.powi(decimals);
    (x * s).round() / s
}

/// Every catalogued Table 1 cell for `year` the tabulation does not reproduce at the
/// published precision. A year with no catalogued cells is one mismatch.
pub fn check_table1(year: u16, days: &[Day]) -> Vec<Mismatch> {
    let Some((_, published)) = TABLE1.iter().find(|(y, _)| *y == year) else {
        return vec![Mismatch {
            year,
            category: "none catalogued",
            measure: "",
            published: f64::NAN,
            tabulated: f64::NAN,
        }];
    };
    let tabulated = [
        table1(days, |d| d.purchasing_minutes),
        table1(days, |d| d.working_minutes),
    ];
    let mut out = Vec::new();
    for (k, cat) in [Category::Purchasing, Category::Working]
        .into_iter()
        .enumerate()
    {
        for m in 0..3 {
            let t = round(tabulated[k][m], DECIMALS[m]);
            if (t - published[k][m]).abs() > 1e-9 {
                out.push(Mismatch {
                    year,
                    category: cat.label(),
                    measure: MEASURES[m],
                    published: published[k][m],
                    tabulated: t,
                });
            }
        }
    }
    out
}

/// The per-year measures the report carries, for one day type.
pub fn measures(days: &[Day], day: Option<DayType>) -> [(&'static str, f64); 5] {
    [
        (
            "travel_episodes",
            mean(days, day, |d| f64::from(d.episodes)),
        ),
        (
            "work_travel_episodes",
            mean(days, day, |d| f64::from(d.work_episodes)),
        ),
        (
            "purchasing_travel_episodes",
            mean(days, day, |d| f64::from(d.purchasing_episodes)),
        ),
        (
            "travel_minutes",
            mean(days, day, |d| f64::from(d.travel_minutes)),
        ),
        (
            "share_with_no_travel",
            mean(days, day, |d| f64::from(u8::from(d.episodes == 0))),
        ),
    ]
}

const DAYS: [(&str, Option<DayType>); 3] = [
    ("all_days", None),
    ("weekday", Some(DayType::Weekday)),
    ("weekend_and_holiday", Some(DayType::WeekendOrHoliday)),
];

/// The report written to `.yidam/computed/`. If either year's Table 1 check fails, the
/// measures are withheld and the mismatches are the report.
pub fn report(years: &[(u16, Vec<Day>)], inputs: &[&str]) -> String {
    let mismatches: Vec<Mismatch> = years
        .iter()
        .flat_map(|(y, d)| check_table1(*y, d))
        .collect();
    let mut y = String::new();
    let _ = writeln!(
        y,
        "# Written by crates/atus-travel-episodes. A report, not a signal table."
    );
    let _ = writeln!(
        y,
        "source: .yidam/catalog/bls-atus-2017-2022-microdata-activity-respondent.md"
    );
    let _ = writeln!(y, "inputs: [{}]", inputs.join(", "));
    let _ = writeln!(y, "method: |");
    for line in [
        "Respondents: every record on each year's Respondent file, persons 15+, weighted by",
        "TUFINLWGT (User's Guide, chapter 7, p. 39: the weight for 2006-2019 and for 2021 and",
        "later). A measure is the weighted mean over respondents of a per-diary-day count.",
        "Travel episodes: Activity-file records whose TRCODE begins 18. Each carries one",
        "purpose, mostly that of the activity after it (Exhibit 5.1), so a chained trip is one",
        "episode per stop. Work travel is 1805. Purchasing travel is travel in the Appendix H",
        "purchasing category (1807, 1808, 1809, 181001, 181099). Travel minutes are TUACTDUR24.",
        "Day types are Table 4's: weekday is TUDIARYDAY 2-6 with TRHOLIDAY 0; the rest are",
        "Saturday, Sunday and holiday. se is Kish's approximation from the final weights alone;",
        "the replicate weights are not read. The bridge and weights are tested by reproducing",
        "each year's Table 1 Total cells for purchasing and for working, travel included.",
    ] {
        let _ = writeln!(y, "  {line}");
    }
    let _ = writeln!(y, "check:");
    let _ = writeln!(
        y,
        "  against: [.yidam/catalog/bls-atus-2017-results.md, .yidam/catalog/bls-atus-2022-results.md]"
    );
    let _ = writeln!(y, "  cells: {}", TABLE1.len() * 6);
    let _ = writeln!(y, "  reproduced: {}", TABLE1.len() * 6 - mismatches.len());
    if !mismatches.is_empty() {
        let _ = writeln!(y, "  mismatches:");
        for m in &mismatches {
            let _ = writeln!(
                y,
                "    - {{year: {}, category: \"{}\", measure: {}, published: {}, tabulated: {}}}",
                m.year, m.category, m.measure, m.published, m.tabulated
            );
        }
        let _ = writeln!(y, "measures: withheld");
        return y;
    }
    let _ = writeln!(y, "years:");
    for (year, days) in years {
        let _ = writeln!(y, "  {year}:");
        let _ = writeln!(y, "    respondents: {}", days.len());
        for (key, day) in DAYS {
            let _ = writeln!(y, "    {key}:");
            for (name, v) in measures(days, day) {
                let _ = writeln!(y, "      {name}: {v:.3}");
            }
        }
        let se = kish_se(days, None, |d| f64::from(d.episodes));
        let _ = writeln!(y, "    travel_episodes_se_all_days: {se:.4}");
    }
    if let [(y0, a), (y1, b)] = years {
        let _ = writeln!(y, "ratio_{y1}_over_{y0}:");
        for (key, day) in DAYS {
            let _ = writeln!(y, "  {key}:");
            for ((name, va), (_, vb)) in measures(a, day).into_iter().zip(measures(b, day)) {
                let _ = writeln!(y, "    {name}: {:.3}", vb / va);
            }
        }
        let (ma, mb) = (
            mean(a, None, |d| f64::from(d.episodes)),
            mean(b, None, |d| f64::from(d.episodes)),
        );
        let (sa, sb) = (
            kish_se(a, None, |d| f64::from(d.episodes)),
            kish_se(b, None, |d| f64::from(d.episodes)),
        );
        let r = mb / ma;
        let se = r * ((sa / ma).powi(2) + (sb / mb).powi(2)).sqrt();
        let _ = writeln!(y, "  travel_episodes_se_all_days: {se:.4}");
    }
    y
}
