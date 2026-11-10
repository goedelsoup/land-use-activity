#!/bin/sh
# Invoked by `yidam run atus-travel-episodes` from the scratch tree its `reads` resolve to.
# Cargo's build output goes outside that tree, so the step writes only its report.
set -eu
in="${YIDAM_IN:-.}"
out="$YIDAM_OUT/.yidam/computed"
mkdir -p "$out"
export CARGO_TARGET_DIR="${TMPDIR:-/tmp}/yidam-atus-travel-episodes-target"
cargo run --release --locked --quiet --manifest-path "$in/crates/Cargo.toml" \
  -p atus-travel-episodes -- \
  "$in/crates/atus-travel-episodes/fixtures" \
  "$out/atus-travel-episodes-2017-2022.yml"
