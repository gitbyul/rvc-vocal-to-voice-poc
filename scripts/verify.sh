#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."

python3 scripts/validate_docs.py
python3 scripts/guard_architecture.py
python3 scripts/check_exec_plans.py

if python3 -c "import pytest" >/dev/null 2>&1; then
  python3 -m pytest -q
else
  echo "pytest not installed; skipping tests"
fi
