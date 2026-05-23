#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."

PYTHON_BIN="${PYTHON:-python3}"
if [ -z "${PYTHON:-}" ] && [ -x ".venv/bin/python" ]; then
  PYTHON_BIN=".venv/bin/python"
fi
case "$PYTHON_BIN" in
  /*) PYTHON_BIN_ABS="$PYTHON_BIN" ;;
  *) PYTHON_BIN_ABS="$PWD/$PYTHON_BIN" ;;
esac

"$PYTHON_BIN" -m py_compile scripts/check_commit_message.py scripts/check_commit_ready.py scripts/check_git_hooks.py scripts/check_artifacts.py scripts/check_development_docs.py scripts/check_secrets.py scripts/check_commit_range.py scripts/check_pr_plan.py scripts/check_test_handoff.py scripts/check_worktree_clean.py scripts/update_run_artifact.py scripts/slugify.py
find backend/src backend/tests backend/alembic -name '*.py' -print0 | xargs -0 "$PYTHON_BIN" -m py_compile
"$PYTHON_BIN" scripts/validate_docs.py
"$PYTHON_BIN" scripts/check_development_docs.py
"$PYTHON_BIN" scripts/guard_architecture.py
"$PYTHON_BIN" scripts/check_exec_plans.py
"$PYTHON_BIN" scripts/check_artifacts.py
"$PYTHON_BIN" scripts/check_secrets.py
"$PYTHON_BIN" scripts/check_git_hooks.py
(
  cd backend
  "$PYTHON_BIN_ABS" -m pytest
)
