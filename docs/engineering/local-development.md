# 로컬 개발

## 애플리케이션 실행

기준 구현 애플리케이션은 `backend/` 아래에 있다. 제품 코드만 확인하거나 테스트할 때는 `backend/`를 작업 기준으로 둔다.

```bash
cd backend
python3 -m pytest
```

## 모델 런타임

향후 RVC/오디오 모델 런타임을 붙일 때는 실제 모델 다운로드가 기본 검증 경로에 포함되지 않게 한다. 모델 저장소, 다운로드 방식, 실행 환경은 아직 정하지 않았다.

에이전트는 기본 검증에 실제 모델 다운로드를 요구하면 안 된다. 코드베이스가 커지면 모델 실행 경계를 분리해 대체 구현으로 검증할 수 있게 한다.

## 하네스 검증

새 clone 환경에서는 먼저 bootstrap을 실행한다.

```bash
./scripts/bootstrap.sh
```

다음을 실행한다.

```bash
./scripts/verify.sh
```

현재 하네스 검증 스크립트는 Python으로 작성되어 있다. 이는 제품 구현 기술 결정이 아니라 저장소 검증 도구 구현 방식이다.

제품 코드 검증이 필요한 경우에도 하네스 진입점은 저장소 루트의 `./scripts/verify.sh`를 유지한다. 스크립트 내부의 앱 테스트는 `backend/` 기준으로 실행한다.

## Git hook 설치

커밋 자동화 하네스를 로컬 Git hook으로 설치하려면 다음을 실행한다. 일반적으로는 `bootstrap.sh`가 이 작업을 대신한다.

```bash
./scripts/install_git_hooks.sh
```

설치 후 커밋 전에는 활성 실행 계획과 기본 검증을 확인하고, 커밋 메시지는 Conventional Commits와 한국어 규칙을 검사한다.

설치 상태를 확인하려면 다음을 실행한다.

```bash
python3 scripts/check_git_hooks.py --installed
```

hook을 설치하지 않으면 직접 `git commit`을 실행할 때 커밋 전 정책 강제가 약해진다. 이 경우에도 `./scripts/harness_commit.sh`를 사용하면 동일한 검증 흐름을 실행할 수 있다.

## 작업 worktree 생성

`main` 직접 작업을 피하려면 현재 작업 내용을 기준으로 브랜치 이름을 정하고 별도 worktree를 만든다. 브랜치 이름은 `docs/branch-naming-policy`, `feat/voice-sample-upload`, `fix/consent-audit-check`처럼 `<kind>/<work-slug>` 형식을 따른다. 상세 규칙은 `docs/engineering/commit-automation.md`의 작업 브랜치 명명 규칙을 따른다.

```bash
./scripts/create_worktree.sh feat/voice-sample-upload
```

작업 시작 자동화를 사용할 때도 작업 성격이 명확하면 두 번째 인자로 브랜치 이름을 지정한다.

```bash
./scripts/start_task.sh "브랜치 명명 규칙 문서화" docs/branch-naming-policy
```

Codex가 새 작업을 시작할 때는 worktree와 실행 계획을 함께 만드는 래퍼를 우선 사용한다.

```bash
./scripts/start_codex_worktree.sh "보컬 업로드 API 추가" feat/vocal-upload
```

명령이 성공하면 출력된 경로로 이동해 작업한다.

여러 에이전트가 동시에 작업할 때는 각 에이전트가 서로 다른 worktree 경로에서 작업해야 한다. `main` worktree는 병합과 최종 검증 전용으로 두고, 구현이나 문서 작성은 작업 worktree에서만 수행한다. 같은 물리 worktree에서 다른 작업의 파일이 생성되면 실행 계획 범위 밖 untracked 변경으로 커밋이 차단된다.

## 커밋 절차

기본 흐름:

1. 현재 작업 내용을 기준으로 이름을 정한 작업 브랜치 또는 worktree를 만든다.
2. `docs/exec-plans/active/`에 실행 계획을 작성하고 `영향 파일` 범위를 적는다.
3. 구현 또는 문서 변경을 수행한다.
4. 커밋할 변경만 스테이징한다.
5. unstaged 또는 untracked 변경은 별도 보관하거나 모두 스테이징한다.
6. `./scripts/verify.sh`를 실행한다.
7. `./scripts/harness_commit.sh "docs(scope): 한국어 설명"`으로 커밋한다.

Codex worktree에서는 완료 래퍼를 사용할 수 있다.

```bash
./scripts/finish_codex_worktree_task.sh "feat(api): 보컬 업로드 API를 추가"
```

이 명령은 `finish_task.sh`, `git add -A`, `harness_commit.sh`, `harness_merge.sh`를 순서대로 실행한다. 병합 대상 `main` worktree가 깨끗하지 않거나 검증이 실패하면 중단한다.

활성 실행 계획이 여러 개 있으면 완료할 계획 경로를 두 번째 인자로 넘긴다.

본문이나 푸터가 필요한 경우:

```bash
./scripts/harness_commit.sh -F commit-message.txt
```

계획 없이 처리해야 하는 예외는 기본 흐름이 아니다. 필요한 경우 `HARNESS_ALLOW_NO_PLAN=1`과 `HARNESS_BYPASS_REASON`을 함께 사용한다.

## worktree와 staging

Git worktree는 각 worktree마다 별도 index를 가진다. 작업 worktree에서 staged 상태인 파일은 main worktree의 `git status`에 보이지 않는다.

따라서 작업 worktree 흐름에서는 다음 순서를 지킨다.

1. 작업 worktree에서 변경한다.
2. 작업 worktree에서 `git add`를 실행한다.
3. 작업 worktree에서 `./scripts/harness_commit.sh ...`로 커밋한다.
4. 작업 worktree가 clean 상태인지 확인한다.
5. main worktree 또는 작업 worktree에서 `./scripts/harness_merge.sh <작업-브랜치>`를 실행한다.

작업 worktree에 staged/unstaged/untracked 변경이 남아 있으면 병합은 차단된다.

작업 브랜치가 별도 worktree에 checkout되어 있지 않은 경우 `harness_merge.sh`는 임시 source worktree를 만들어 검증할 수 있다. 다만 이 기능은 병합 fallback이며, 정상적인 시작 방식은 여전히 `start_codex_worktree.sh`로 작업별 worktree를 만드는 것이다.

병합이 성공하면 `harness_merge.sh`가 source 작업 worktree와 병합된 source 브랜치를 자동으로 정리한다. 병합 이후에는 `main`의 커밋, completed 실행 계획, run artifact가 추적 근거가 되므로 병합된 작업 브랜치와 worktree를 장기간 남기지 않는다.
