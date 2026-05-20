#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."

git_dir="$(git rev-parse --git-dir)"
mkdir -p "$git_dir/hooks"

cp githooks/pre-commit "$git_dir/hooks/pre-commit"
cp githooks/commit-msg "$git_dir/hooks/commit-msg"
chmod +x "$git_dir/hooks/pre-commit" "$git_dir/hooks/commit-msg"

echo "installed git hooks into $git_dir/hooks"
