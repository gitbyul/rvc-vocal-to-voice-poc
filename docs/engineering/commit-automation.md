# 커밋 자동화 하네스

이 문서는 AI가 커밋 과정에서 사람의 개입을 최소화하되, 잘못된 직접 커밋을 막기 위한 규칙을 정의한다. 제품 구현 기술 스택과는 별개로 Git 운영 하네스에만 적용한다.

## 목표

- AI가 커밋 메시지를 임의 형식으로 작성하지 못하게 한다.
- 계획 없이 변경한 코드는 커밋하지 못하게 한다.
- 실행 계획의 영향 범위를 벗어난 변경은 커밋하지 못하게 한다.
- 기본 검증을 통과하지 못한 변경은 커밋하지 못하게 한다.
- unstaged 또는 untracked 변경이 검증 결과를 오염시키지 못하게 한다.
- `main` 브랜치 직접 커밋을 기본 차단하고, 별도 작업 브랜치 또는 Git worktree에서 작업하게 한다.
- 사람이 매번 수동으로 커밋 메시지를 작성하거나 검증 명령을 기억하지 않아도 되게 한다.

## Conventional Commits 규칙

커밋 메시지는 Conventional Commits 1.0.0 구조를 따른다.

```text
<type>[optional scope]: <description>

[optional body]

[optional footer(s)]
```

이 저장소의 추가 규칙:

- `type`은 소문자 영문으로 작성한다.
- 허용 타입은 `feat`, `fix`, `docs`, `style`, `refactor`, `perf`, `test`, `build`, `ci`, `chore`, `revert`다.
- `scope`는 선택 사항이며 영문 소문자, 숫자, `-`만 허용한다.
- `description`은 반드시 한국어를 포함해야 한다.
- 본문을 작성할 경우 본문도 한국어를 포함해야 한다.
- `BREAKING CHANGE:` 또는 `BREAKING-CHANGE:` 푸터를 사용할 수 있으며, 설명은 한국어를 포함해야 한다.
- 예외적으로 `Refs: #123`, `Closes: #123`, `Reviewed-by: 이름` 같은 푸터 토큰은 허용한다.

예시:

```text
docs(harness): 커밋 자동화 규칙을 추가
```

```text
feat(workflow)!: 작업 브랜치 검증 흐름을 강제

main 직접 커밋을 차단하고 활성 실행 계획이 있는 경우에만 커밋을 허용한다.

BREAKING CHANGE: 기존 수동 커밋 흐름은 하네스 검증을 통과해야 한다.
```

## 기본 커밋 흐름

1. 현재 작업 내용을 기준으로 작업 브랜치 이름을 정하고, 작업 브랜치 또는 Git worktree에서 작업한다.
2. `docs/exec-plans/active/`에 실행 계획을 둔다.
3. 실행 계획의 `영향 파일` 섹션에 변경 가능한 파일 범위를 적는다.
4. 변경을 스테이징한다.
5. unstaged 또는 untracked 변경이 남아 있지 않은지 확인한다.
6. `./scripts/harness_commit.sh "<커밋 메시지>"`를 실행한다.
7. 스크립트가 커밋 메시지, 브랜치 정책, 실행 계획, 영향 파일 범위, 기본 검증을 확인한다.
8. 모든 검증이 통과하면 커밋한다.

## 작업 브랜치 명명 규칙

작업 브랜치 이름은 현재 작업의 목적을 드러내야 한다. `temp`, `test`, `work`, `ai`, `wip`처럼 내용이 없는 이름은 사용하지 않는다.

형식:

```text
<kind>/<work-slug>
```

- `kind`는 변경 성격에 맞춰 `feat`, `fix`, `docs`, `test`, `refactor`, `chore`, `ci` 중 하나를 우선 사용한다.
- `work-slug`는 현재 작업 제목이나 실행 계획 목표를 영어 소문자 kebab-case로 요약한다.
- 브랜치 이름은 가능하면 2~6개 단어로 유지한다.
- 같은 목적의 후속 작업은 기존 브랜치를 재사용하고, 목적이 달라지면 새 브랜치를 만든다.
- `main`, `master`, 릴리스 브랜치, 원격 보호 브랜치 이름은 작업 브랜치로 사용하지 않는다.

예시:

```text
docs/branch-naming-policy
feat/voice-sample-upload
fix/consent-audit-check
test/model-job-handoff
chore/update-harness-scripts
```

`./scripts/start_task.sh`는 기본적으로 작업 이름을 slug로 바꿔 `task/<slug>` 브랜치를 만든다. 작업 성격이 명확하면 두 번째 인자로 명명 규칙을 따르는 브랜치 이름을 넘긴다.

```bash
./scripts/start_task.sh "브랜치 명명 규칙 문서화" docs/branch-naming-policy
```

영향 파일 범위는 staged 된 실행 계획을 우선 근거로 삼는다. 실행 계획 완료 커밋처럼 `docs/exec-plans/completed/*.md`가 staged 된 경우에는 해당 완료 계획의 `영향 파일` 섹션을 사용한다. staged 된 실행 계획이 없으면 현재 active 실행 계획을 사용한다.

## Git hook

Git hook은 다음 파일을 사용한다.

- `githooks/pre-commit`: 중앙 하네스의 pre-commit 검사로 위임해 브랜치 정책, 활성 계획, 기본 검증을 확인한다.
- `githooks/commit-msg`: 중앙 하네스의 commit-msg 검사로 위임해 커밋 메시지가 Conventional Commits와 한국어 규칙을 지키는지 확인한다.

설치:

```bash
./scripts/install_git_hooks.sh
```

새 clone 환경에서는 다음 bootstrap 명령을 먼저 실행한다.

```bash
./scripts/bootstrap.sh
```

bootstrap은 `core.hooksPath=githooks`를 설정하고 기본 검증을 실행한다. 중앙 하네스 0.5.0부터 bootstrap/update/install 흐름은 초기 Git 저장소의 로컬 주 브랜치가 `main`이 되도록 보장한다. 이 동작만 별도로 확인하거나 적용해야 하면 다음 wrapper를 사용한다.

```bash
./scripts/ensure_main_branch.sh
```

hook 설치 상태 확인:

```bash
./scripts/harness_status.sh --check
./scripts/verify.sh
```

`./scripts/harness_status.sh --check`는 `.codex-harness.yml`의 중앙 하네스 source/version과 관리 wrapper 존재 여부를 확인한다. `./scripts/verify.sh`는 중앙 하네스 검증과 프로젝트별 `./scripts/project_verify.sh`를 함께 실행한다.

## Git worktree 생성

`main` 직접 작업을 피하려면 다음 명령으로 별도 작업 공간을 만든다.

```bash
./scripts/create_worktree.sh feat/voice-sample-upload
```

두 번째 인자로 원하는 경로를 지정할 수 있다.

```bash
./scripts/create_worktree.sh docs/branch-naming-policy ../rvc-docs-branch-naming
```

Codex 작업은 worktree 생성과 실행 계획 생성을 한 번에 묶은 명령을 기본으로 사용한다.

```bash
./scripts/start_codex_worktree.sh "작업 이름" chore/work-slug
```

세 번째 인자로 worktree 경로를 지정할 수 있다.

```bash
./scripts/start_codex_worktree.sh "작업 이름" chore/work-slug ../rvc-work-slug
```

이 명령은 현재 `main` 또는 `master` worktree가 깨끗할 때만 새 worktree를 만든다. 이미 진행 중인 변경이 있으면 먼저 커밋하거나 별도 worktree에서 작업을 시작한다.

## 에이전트별 worktree 격리

여러 에이전트가 동시에 작업할 때는 에이전트마다 물리적으로 다른 Git worktree를 사용한다. 같은 worktree에서 서로 다른 에이전트가 파일을 만들면 untracked 파일, active 실행 계획, run artifact, staged 변경이 섞이고 커밋 하네스가 이를 현재 작업의 변경으로 판단해 차단한다.

운영 원칙:

- `main` worktree는 병합과 최종 검증 전용으로 유지한다.
- 새 에이전트 작업은 `./scripts/start_codex_worktree.sh`로 시작한다.
- 한 worktree에는 한 작업의 active 실행 계획만 둔다.
- 작업 중 다른 작업 파일이 생성되면 해당 작업 전용 worktree로 옮기거나 stash로 임시 보관한다.
- stash는 복구용 보존 수단이며 정상적인 작업 격리 방식으로 사용하지 않는다.

예시:

```bash
./scripts/start_codex_worktree.sh "PM 기획 스킬 도입" docs/pm-planner-skills
./scripts/start_codex_worktree.sh "보컬 업로드 API 추가" feat/voice-sample-upload
```

각 명령이 출력한 경로로 이동해 작업한다. 에이전트가 같은 경로에서 동시에 파일을 만들지 않게 한다.

## 작업 시작과 종료 자동화

하네스 공통 로직의 원본은 `/Users/abyul/Desktop/project/codex-project-harness`에 있고, 이 저장소의 `scripts/*.sh`와 `githooks/*`는 중앙 원본을 호출하는 wrapper다. 공통 하네스 동작을 갱신할 때는 중앙 저장소를 수정하고, 이 프로젝트에서는 다음 명령으로 wrapper/config를 갱신한다.

```bash
/Users/abyul/Desktop/project/codex-project-harness/installer/update.sh .
```

작업 시작:

```bash
./scripts/start_task.sh "작업 이름"
```

이 명령은 작업 브랜치, 활성 실행 계획, 작업 실행 기록을 생성한다.

작업 종료:

```bash
./scripts/finish_task.sh
```

이 명령은 기본 검증을 실행하고, 연결된 `run.md`의 검증 결과를 갱신한 뒤 실행 계획을 `completed/`로 이동한다.

활성 실행 계획이 여러 개 있으면 완료할 계획 경로를 명시한다.

```bash
./scripts/finish_task.sh docs/exec-plans/active/20260523-work.md
```

Codex worktree 작업을 끝낼 때는 다음 명령으로 검증, 실행 계획 완료, 전체 스테이징, 하네스 커밋, `main` 병합을 한 번에 수행한다.

```bash
./scripts/finish_codex_worktree_task.sh "docs(harness): 한국어 커밋 설명"
```

두 번째 인자로 완료할 실행 계획을, 세 번째 인자로 병합 대상 브랜치를 지정할 수 있다.

```bash
./scripts/finish_codex_worktree_task.sh \
  "chore(harness): 작업 자동화 흐름을 개선" \
  docs/exec-plans/active/20260523-work.md \
  main
```

자동 완료 명령은 작업 브랜치 또는 작업 worktree에서만 실행한다. `main` worktree가 깨끗하지 않거나 병합 전후 검증이 실패하면 병합을 중단한다.

활성 실행 계획이 여러 개 있으면 두 번째 인자로 계획 경로를 반드시 지정해야 한다.

원격 PR 기반 흐름을 사용할 때는 커밋, push, PR 생성을 중앙 하네스 wrapper로 연결한다.

```bash
./scripts/finish_codex_pr_task.sh "docs(scope): 한국어 커밋 설명"
./scripts/harness_publish.sh "docs(scope): 한국어 커밋 설명" --pr --dry-run
```

PR 생성에는 GitHub CLI(`gh`)가 필요하다. 설치 가능 여부를 확인하거나 설치 helper를 실행하려면 다음 wrapper를 사용한다.

```bash
./scripts/install_github_cli.sh --dry-run
./scripts/install_github_cli.sh
```

이미 커밋 준비가 끝났고 원격 반영만 확인하려면 다음 wrapper를 사용한다.

```bash
./scripts/harness_push.sh --dry-run
./scripts/open_pr.sh --base main --dry-run
```

## 우회 규칙

우회는 기본값이 아니다. 필요한 경우 명시적으로 환경 변수를 지정한다.

- `HARNESS_ALLOW_MAIN_COMMIT=1`: `main` 브랜치 직접 커밋 허용
- `HARNESS_ALLOW_NO_PLAN=1`: 활성 실행 계획 없이 커밋 허용
- `HARNESS_ALLOW_DIRTY_WORKTREE=1`: unstaged 또는 untracked 변경이 있는 상태에서 커밋 허용

우회할 때는 `HARNESS_BYPASS_REASON`을 반드시 함께 지정한다.

```bash
HARNESS_ALLOW_MAIN_COMMIT=1 \
HARNESS_BYPASS_REASON="문서 전용 긴급 수정" \
./scripts/harness_commit.sh "docs(harness): 커밋 규칙을 보완"
```

우회 사유는 `.git/harness-bypass.log`에 기록된다. 최종 응답이나 실행 계획에도 이유를 남긴다.

우회 사유는 최소한 다음 내용을 포함한다.

- 사유: 왜 기본 하네스 경로를 사용할 수 없는가
- 적용 범위: 어떤 파일 또는 어떤 커밋에만 적용되는가
- 재발 방지: 같은 우회가 반복되지 않도록 무엇을 정리할 것인가

## 다중 줄 커밋 메시지

본문이나 푸터가 필요한 커밋은 메시지 파일을 사용한다.

```bash
./scripts/harness_commit.sh -F commit-message.txt
```

메시지 파일도 동일하게 Conventional Commits와 한국어 규칙을 검사한다.

## 머지 정책

AI는 기본적으로 `main`에서 직접 작업하지 않는다. 권장 흐름은 다음 중 하나다.

- 별도 브랜치에서 작업 후 검증이 통과하면 병합한다.
- 별도 Git worktree에서 작업 후 검증이 통과하면 병합한다.

자동 병합은 다음 명령으로 수행한다.

```bash
./scripts/harness_merge.sh <작업-브랜치>
```

병합 스크립트는 다음을 확인한다.

- `main` worktree와 작업 브랜치가 checkout된 worktree가 모두 깨끗한지
- 작업 브랜치 worktree에 staged/unstaged/untracked 변경이 남아 있지 않은지
- 작업 브랜치에서 `./scripts/verify.sh`가 통과하는지
- PR 또는 병합 범위에 completed 실행 계획이 있는지
- active 실행 계획이 남아 있지 않은지
- completed 실행 계획에 구현 담당과 테스트 담당이 분리되어 있는지
- 테스트 명령과 통과 결과가 실행 계획에 기록되어 있는지
- `main` 병합 후 `./scripts/verify.sh`가 다시 통과하는지
- 병합 성공 후 source 작업 worktree와 source 브랜치를 정리하는지

현재 병합 방식은 `--ff-only`다. fast-forward가 불가능하면 수동으로 rebase 또는 PR 흐름을 선택한다.

`harness_merge.sh`는 `main` worktree 또는 작업 worktree 어느 쪽에서 실행해도 된다. 스크립트는 `git worktree list`를 기준으로 `main`과 작업 브랜치의 worktree를 찾아 각각 검증한다.

작업 브랜치가 별도 worktree에 checkout되어 있지 않으면 `harness_merge.sh`는 `/private/tmp` 아래 임시 source worktree를 생성해 검증한 뒤 정리한다. 이 fallback은 이미 커밋된 작업 브랜치 검증을 돕기 위한 것이며, 새 작업을 같은 worktree에서 시작해도 된다는 의미가 아니다.

Git worktree는 worktree별로 index가 분리된다. 따라서 작업 worktree에서 `git add`만 하고 커밋하지 않은 변경은 main worktree에서 보이지 않는다. 병합 전에는 작업 worktree에서 모든 변경을 커밋해야 하며, `harness_merge.sh`는 대상 브랜치 worktree의 staged/unstaged/untracked 변경을 검사한다.

병합이 성공하면 하네스는 source 작업 worktree를 제거하고 병합된 source 브랜치를 `git branch -d`로 삭제한다. 브랜치 삭제가 필요한 기록은 커밋, completed 실행 계획, run artifact에 남긴다. 자동 정리에 실패하면 병합은 유지하고 수동 정리 명령을 출력한다.

## PR 하네스

원격 리뷰와 스쿼시 머지는 `docs/engineering/pr-automation.md`를 따른다.

```bash
./scripts/open_pr.sh main
./scripts/squash_merge_pr.sh <pr-number>
```
