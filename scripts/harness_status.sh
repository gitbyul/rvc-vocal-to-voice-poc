#!/usr/bin/env bash
set -euo pipefail

repo_root="$(cd "$(dirname "$0")/.." && pwd)"
harness_root="/Users/abyul/Desktop/project/codex-project-harness"

"$harness_root/installer/status.sh" "$repo_root" "$@"
