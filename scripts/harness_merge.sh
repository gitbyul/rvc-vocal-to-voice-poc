#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."

source_branch="${1:-$(git branch --show-current)}"
main_branch="${2:-main}"

if [ -z "$source_branch" ]; then
  echo "병합할 작업 브랜치를 찾지 못했습니다."
  exit 2
fi

case "$source_branch" in
  main|master)
    echo "main/master 브랜치는 자기 자신으로 병합할 수 없습니다."
    exit 1
    ;;
esac

if ! git diff --quiet || ! git diff --cached --quiet || [ -n "$(git ls-files --others --exclude-standard)" ]; then
  echo "현재 worktree가 깨끗해야 합니다."
  exit 1
fi

source_worktree="$(python3 - <<PY
import subprocess
from pathlib import Path
root = Path.cwd()
target = "$source_branch"
output = subprocess.check_output(["git", "worktree", "list", "--porcelain"], text=True)
path = None
found = None
for line in output.splitlines():
    if line.startswith("worktree "):
        path = line.removeprefix("worktree ")
    elif line == f"branch refs/heads/{target}" and path:
        found = path
        break
print(found or str(root))
PY
)"

python3 scripts/check_worktree_clean.py "$source_branch"

(
  cd "$source_worktree"
  ./scripts/verify.sh
  python3 scripts/check_pr_plan.py --base "$main_branch" --branch "$source_branch"
  python3 scripts/check_test_handoff.py --base "$main_branch" --branch "$source_branch"
)

git switch "$main_branch"
git merge --ff-only "$source_branch"
./scripts/verify.sh

echo "merged $source_branch into $main_branch"
