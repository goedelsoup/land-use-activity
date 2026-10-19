#!/bin/sh
# Invoked by `yidam run atus-place-by-hour` from the scratch tree its `reads` resolve to.
# Cargo's build output goes outside that tree, so the step writes only its report.
set -eu
in="${YIDAM_IN:-.}"
out="$YIDAM_OUT/.yidam/computed"
mkdir -p "$out"
export CARGO_TARGET_DIR="${TMPDIR:-/tmp}/yidam-atus-place-by-hour-target"
cargo run --release --locked --quiet --manifest-path "$in/crates/Cargo.toml" \
  -p atus-place-by-hour -- \
  "$in/crates/atus-place-by-hour/fixtures/atusact-2025.zip" \
  "$in/crates/atus-place-by-hour/fixtures/atusresp-2025.zip" \
  "$out/atus-2025-place-by-hour.yml"
