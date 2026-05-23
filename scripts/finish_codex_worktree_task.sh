#!/usr/bin/env bash
set -euo pipefail

repo_root="$(cd "$(dirname "$0")/.." && pwd)"
harness_root="/Users/abyul/Desktop/project/codex-project-harness"

HARNESS_PROJECT_ROOT="$repo_root" "$harness_root/harness/scripts/finish_codex_worktree_task.sh" "$@"
