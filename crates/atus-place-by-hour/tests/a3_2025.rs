//! The gate the own-tabulations decision sets: before any split is used, the tabulation
//! reproduces the published 2025 Table A-3 cells at one decimal, and before any day-type
//! split is used, the day-type definition reproduces the published 2025 Table 4, and before
//! any occupation split is used, the main-job scope reproduces the published 2025 Table 7.

use std::path::Path;

use atus_place_by_hour::{
    category, check_a3_2025, check_table4_2025, check_table7_2025, diary_offset,
    main_job_at_workplace, parse, read_member, snapshot, snapshot_on, Category, DayType,
};

fn fixtures() -> Vec<atus_place_by_hour::Respondent> {
    let dir = Path::new(env!("CARGO_MANIFEST_DIR")).join("fixtures");
    parse(
        &read_member(&dir.join("atusact-2025.zip"), "atusact_2025.dat").unwrap(),
        &read_member(&dir.join("atusresp-2025.zip"), "atusresp_2025.dat").unwrap(),
    )
    .unwrap()
}

#[test]
fn reproduces_every_catalogued_a3_2025_cell() {
    let respondents = fixtures();
    assert_eq!(respondents.len(), 6146);
    assert_eq!(check_a3_2025(&respondents), vec![]);
}

#[test]
fn place_splits_sum_to_the_category() {
    let s = snapshot(&fixtures(), 20);
    let leisure: f64 = s
        .cells
        .iter()
        .filter(|((c, _), _)| *c == Some(Category::Leisure))
        .map(|(_, v)| 100.0 * v.0 / s.total_weight)
        .sum();
    assert!((leisure - s.percent(Some(Category::Leisure))).abs() < 1e-9);
}

#[test]
fn bridge_follows_appendix_h() {
    assert_eq!(category("050101"), Some(Category::Working));
    assert_eq!(category("180501"), Some(Category::Working));
    assert_eq!(category("100304"), Some(Category::Purchasing));
    assert_eq!(category("100201"), None); // civic obligations: organizational, not purchasing
    assert_eq!(category("181201"), Some(Category::Leisure));
    assert_eq!(category("010201"), None); // grooming is personal care, not sleeping
}

#[test]
fn diary_day_starts_at_four() {
    assert_eq!(diary_offset("04:00:00"), Ok(0));
    assert_eq!(diary_offset("03:59:00"), Ok(1439));
    assert_eq!(diary_offset("00:00:00"), Ok(1200));
}

#[test]
fn reproduces_every_catalogued_table4_2025_cell() {
    assert_eq!(check_table4_2025(&fixtures()), vec![]);
}

#[test]
fn day_types_follow_table4() {
    assert_eq!(DayType::of(2, false), DayType::Weekday);
    assert_eq!(DayType::of(6, false), DayType::Weekday);
    assert_eq!(DayType::of(1, false), DayType::WeekendOrHoliday);
    assert_eq!(DayType::of(7, false), DayType::WeekendOrHoliday);
    assert_eq!(DayType::of(4, true), DayType::WeekendOrHoliday);
}

#[test]
fn day_types_partition_the_respondents() {
    let r = fixtures();
    let all = snapshot(&r, 10);
    let parts: f64 = DayType::ALL
        .into_iter()
        .map(|d| snapshot_on(&r, 10, Some(d)).total_weight)
        .sum();
    assert!((parts - all.total_weight).abs() < 1e-6 * all.total_weight);
}

#[test]
fn reproduces_every_catalogued_table7_2025_cell() {
    assert_eq!(check_table7_2025(&fixtures()), vec![]);
}

#[test]
fn occupation_universes_partition_the_employed() {
    let respondents = fixtures();
    let (_, _, all) = main_job_at_workplace(&respondents, 10, None);
    let parts: u32 = (1..=10)
        .map(|o| main_job_at_workplace(&respondents, 10, Some(o)).2)
        .sum();
    assert_eq!(parts, all);
}
