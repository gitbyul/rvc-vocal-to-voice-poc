#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."

python3 -m py_compile scripts/check_commit_message.py scripts/check_commit_ready.py scripts/check_git_hooks.py scripts/check_artifacts.py scripts/check_development_docs.py scripts/check_secrets.py scripts/check_commit_range.py scripts/check_pr_plan.py scripts/check_test_handoff.py scripts/check_worktree_clean.py scripts/update_run_artifact.py scripts/slugify.py
python3 scripts/validate_docs.py
python3 scripts/check_development_docs.py
python3 scripts/guard_architecture.py
python3 scripts/check_exec_plans.py
python3 scripts/check_artifacts.py
python3 scripts/check_secrets.py
python3 scripts/check_git_hooks.py
