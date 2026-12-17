#!/usr/bin/env bash
set -euo pipefail

podman run --rm -v "$(pwd)/out:/out" calculator:ci \
  python3 batch_runner.py "smoke.csv" "/out/smoke-results.csv"

test -s "out/smoke-results.csv"
diff -u "data/smoke-expected.csv" "out/smoke-results.csv"
echo $? "Smoke check passed: results match expected"
