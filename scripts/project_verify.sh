#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."

PYTHON_BIN="${PYTHON:-python3}"
if [ -z "${PYTHON:-}" ] && [ -x ".venv/bin/python" ]; then
  PYTHON_BIN="$PWD/.venv/bin/python"
fi

"$PYTHON_BIN" scripts/validate_docs.py
"$PYTHON_BIN" scripts/check_development_docs.py
find backend/src backend/tests backend/alembic -name '*.py' -print0 | xargs -0 "$PYTHON_BIN" -m py_compile

(
  cd backend
  "$PYTHON_BIN" -m pytest
)
