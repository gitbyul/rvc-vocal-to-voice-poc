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

branch_worktree() {
  local branch="$1"
  python3 - "$branch" <<'PY'
import subprocess
import sys

target = sys.argv[1]
output = subprocess.check_output(["git", "worktree", "list", "--porcelain"], text=True)
path = None
found = None
for line in output.splitlines():
    if line.startswith("worktree "):
        path = line.removeprefix("worktree ")
    elif line == f"branch refs/heads/{target}" and path:
        found = path
        break
print(found or "")
PY
}

source_worktree="$(branch_worktree "$source_branch")"
main_worktree="$(branch_worktree "$main_branch")"

if [ -z "$source_worktree" ]; then
  echo "작업 브랜치가 checkout된 worktree를 찾지 못했습니다: $source_branch"
  exit 1
fi

if [ -z "$main_worktree" ]; then
  echo "main worktree를 찾지 못했습니다: $main_branch"
  exit 1
fi

python3 scripts/check_worktree_clean.py "$source_branch"
python3 scripts/check_worktree_clean.py "$main_branch"

(
  cd "$source_worktree"
  ./scripts/verify.sh
  python3 scripts/check_pr_plan.py --base "$main_branch" --branch "$source_branch"
  python3 scripts/check_test_handoff.py --base "$main_branch" --branch "$source_branch"
)

(
  cd "$main_worktree"
  git switch "$main_branch"
  git merge --ff-only "$source_branch"
  ./scripts/verify.sh
)

echo "merged $source_branch into $main_branch"
