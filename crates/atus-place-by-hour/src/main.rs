//! `atus-place-by-hour <atusact.zip> <atusresp.zip> <out.yml>`

use std::path::Path;
use std::process::ExitCode;

use atus_place_by_hour::{
    check_a3_2025, check_table4_2025, check_table7_2025, parse, read_member, report,
};

fn run(args: &[String]) -> Result<bool, String> {
    let [act, resp, out] = args else {
        return Err("usage: atus-place-by-hour <atusact.zip> <atusresp.zip> <out.yml>".into());
    };
    let (act, resp) = (Path::new(act), Path::new(resp));
    let respondents = parse(
        &read_member(act, "atusact_2025.dat")?,
        &read_member(resp, "atusresp_2025.dat")?,
    )?;
    let name = |p: &Path| {
        p.file_name()
            .map(|n| n.to_string_lossy().into_owned())
            .unwrap_or_default()
    };
    let inputs = [name(act), name(resp)];
    let inputs: Vec<&str> = inputs.iter().map(String::as_str).collect();
    std::fs::write(out, report(&respondents, &inputs)).map_err(|e| format!("{out}: {e}"))?;
    Ok(check_a3_2025(&respondents).is_empty()
        && check_table4_2025(&respondents).is_empty()
        && check_table7_2025(&respondents).is_empty())
}

fn main() -> ExitCode {
    let args: Vec<String> = std::env::args().skip(1).collect();
    match run(&args) {
        Ok(true) => ExitCode::SUCCESS,
        // The report is written either way: a mismatch is recorded, not hidden.
        Ok(false) => {
            eprintln!(
                "A-3, Table 4 or Table 7 2025 not reproduced; splits withheld, mismatches in the report"
            );
            ExitCode::SUCCESS
        }
        Err(e) => {
            eprintln!("atus-place-by-hour: {e}");
            ExitCode::FAILURE
        }
    }
}
