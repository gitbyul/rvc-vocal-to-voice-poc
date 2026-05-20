#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."

python3 scripts/validate_docs.py
python3 scripts/guard_architecture.py
python3 scripts/check_exec_plans.py
