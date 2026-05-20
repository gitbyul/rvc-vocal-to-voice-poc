#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."

python3 -m py_compile scripts/check_commit_message.py scripts/check_commit_ready.py scripts/check_git_hooks.py scripts/check_artifacts.py
python3 scripts/validate_docs.py
python3 scripts/guard_architecture.py
python3 scripts/check_exec_plans.py
python3 scripts/check_artifacts.py
python3 scripts/check_git_hooks.py
