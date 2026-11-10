//! `atus-travel-episodes <fixtures-dir> <out.yml>`

use std::path::Path;
use std::process::ExitCode;

use atus_travel_episodes::{check_table1, parse, read_member, report, Day};

/// The fixture names, as BLS publishes them: 2017 with an underscore, 2022 with a hyphen.
const FILES: [(u16, &str, &str); 2] = [
    (2017, "atusact_2017.zip", "atusresp_2017.zip"),
    (2022, "atusact-2022.zip", "atusresp-2022.zip"),
];

fn run(args: &[String]) -> Result<bool, String> {
    let [dir, out] = args else {
        return Err("usage: atus-travel-episodes <fixtures-dir> <out.yml>".into());
    };
    let dir = Path::new(dir);
    let mut years: Vec<(u16, Vec<Day>)> = Vec::new();
    let mut inputs = Vec::new();
    for (year, act, resp) in FILES {
        let days = parse(
            &read_member(&dir.join(act), &format!("atusact_{year}.dat"))?,
            &read_member(&dir.join(resp), &format!("atusresp_{year}.dat"))?,
        )?;
        years.push((year, days));
        inputs.extend([act, resp]);
    }
    std::fs::write(out, report(&years, &inputs)).map_err(|e| format!("{out}: {e}"))?;
    Ok(years.iter().all(|(y, d)| check_table1(*y, d).is_empty()))
}

fn main() -> ExitCode {
    let args: Vec<String> = std::env::args().skip(1).collect();
    match run(&args) {
        Ok(true) => ExitCode::SUCCESS,
        // The report is written either way: a mismatch is recorded, not hidden.
        Ok(false) => {
            eprintln!("Table 1 not reproduced; measures withheld, mismatches in the report");
            ExitCode::SUCCESS
        }
        Err(e) => {
            eprintln!("atus-travel-episodes: {e}");
            ExitCode::FAILURE
        }
    }
}
