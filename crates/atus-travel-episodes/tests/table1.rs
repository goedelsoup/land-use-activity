//! The gate the own-tabulations decision sets: before any travel measure is used, the
//! tabulation reproduces each year's published Table 1 cells for purchasing and working,
//! both of which include related travel.

use std::path::Path;

use atus_travel_episodes::{check_table1, mean, parse, read_member, Day};

fn year(y: u16, act: &str, resp: &str) -> Vec<Day> {
    let dir = Path::new(env!("CARGO_MANIFEST_DIR")).join("fixtures");
    parse(
        &read_member(&dir.join(act), &format!("atusact_{y}.dat")).unwrap(),
        &read_member(&dir.join(resp), &format!("atusresp_{y}.dat")).unwrap(),
    )
    .unwrap()
}

#[test]
fn reproduces_every_catalogued_table1_2017_cell() {
    let days = year(2017, "atusact_2017.zip", "atusresp_2017.zip");
    assert_eq!(days.len(), 10223);
    assert_eq!(check_table1(2017, &days), vec![]);
}

#[test]
fn reproduces_every_catalogued_table1_2022_cell() {
    let days = year(2022, "atusact-2022.zip", "atusresp-2022.zip");
    assert_eq!(days.len(), 8136);
    assert_eq!(check_table1(2022, &days), vec![]);
}

#[test]
fn an_uncatalogued_year_is_a_mismatch() {
    assert_eq!(check_table1(2019, &[]).len(), 1);
}

#[test]
fn travel_parts_do_not_exceed_the_whole() {
    let days = year(2022, "atusact-2022.zip", "atusresp-2022.zip");
    assert!(days
        .iter()
        .all(|d| d.work_episodes + d.purchasing_episodes <= d.episodes));
    let all = mean(&days, None, |d| f64::from(d.episodes));
    assert!(all > 0.0);
}
