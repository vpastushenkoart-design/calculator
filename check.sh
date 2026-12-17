#!/bin/sh
set -e 
cd -- "$(dirname -- "$0")"
echo "Calculator quality check"
python3 -m pytest -v 
echo "passed"
