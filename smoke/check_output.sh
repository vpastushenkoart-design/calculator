#!/bin/sh
set -e

diff --strip-trailing-cr smoke/expected.csv docker-results/smoke_output.csv
echo "Smoke test passed"
