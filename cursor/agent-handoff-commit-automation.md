# 커밋 자동화 하네스 인수인계 문서

## 목적

커밋 자동화 하네스의 문서-구현 간 정합성을 맞추고, 온보딩/운영 관점에서 누락된 안내를 보완한다.  
핵심은 **정책의 실제 동작을 문서에 정확히 반영**하고, 다른 에이전트가 동일한 기준으로 후속 작업을 이어가게 하는 것이다.

## 현재 상태 요약

- 커밋 자동화 구성 요소는 이미 존재한다.
  - `docs/engineering/commit-automation.md`
  - `scripts/harness_commit.sh`
  - `scripts/check_commit_message.py`
  - `scripts/check_commit_ready.py`
  - `githooks/pre-commit`
  - `githooks/commit-msg`
  - `scripts/install_git_hooks.sh`
  - `scripts/create_worktree.sh`
- 실행 계획 `docs/exec-plans/completed/0002-commit-automation.md`는 완료 상태다.
- 하지만 문서 간 정책 설명이 완전히 일치하지 않아 운영 혼선 여지가 있다.

## 우선순위별 작업 지시

## P0 (반드시 먼저)

### 1) 실행 계획 정책 정합성 통일

문서상 "작은 수정은 대화 내 짧은 계획으로 충분"이라는 설명과, 실제 커밋 게이트(`check_commit_ready.py`)가 충돌한다.

- 관련 파일
  - `docs/exec-plans/README.md`
  - `docs/engineering/commit-automation.md`
  - `scripts/check_commit_ready.py` (코드 변경이 필요하면)
- 목표
  - "작은 수정" 예외를 유지할지, 제거할지 결정한다.
  - 결정 결과를 문서와 구현 모두 동일하게 맞춘다.
  - 우회 변수(`HARNESS_ALLOW_NO_PLAN`) 사용 기준을 문서에 구체화한다.

### 2) completed 계획 staged 예외를 공식 정책으로 반영

현재 구현은 `docs/exec-plans/completed/*.md`가 staged면 계획 근거로 인정하지만, 정책 문서 설명이 약하다.

- 관련 파일
  - `docs/engineering/commit-automation.md`
  - (필요 시) `docs/exec-plans/README.md`
- 목표
  - "active 계획이 없어도 completed 이동 커밋은 허용" 규칙을 명시한다.
  - 일반 작업과 완료 정리 작업의 차이를 분명히 구분한다.

### 3) 우회 규칙의 기록 위치/형식 명확화

현재 "최종 응답이나 실행 계획에 이유 기록" 수준이라 모호하다.

- 관련 파일
  - `docs/engineering/commit-automation.md`
  - `docs/gardening/doc-gardening.md` (선택)
- 목표
  - 우회 사용 시 최소 기록 템플릿을 문서화한다.
  - 예: 사유, 적용 범위, 재발 방지 액션.

## P1 (바로 이어서)

### 4) 로컬 개발 온보딩 흐름 보강

`local-development.md`에 end-to-end 커밋 절차가 부족하다.

- 관련 파일
  - `docs/engineering/local-development.md`
- 목표
  - hook 설치 + worktree + 실행 계획 + staging + `harness_commit.sh`까지 순차 흐름을 추가한다.
  - hook 미설치 시 제한 사항(직접 `git commit` 시 정책 강제 약화)도 명시한다.

### 5) 하네스 진입점 문서 링크 강화

- 관련 파일
  - `docs/index.md`
  - `AGENTS.md` (필요한 최소 범위에서)
- 목표
  - 사람/에이전트가 커밋 자동화 문서로 빠르게 이동할 수 있게 링크 흐름을 보완한다.

## P2 (후속 개선)

### 6) 테스트 전략 문서 반영

- 관련 파일
  - `docs/engineering/testing-strategy.md`
- 목표
  - 현재 검사 목록에 커밋 하네스 검사(`check_commit_message.py`, `check_commit_ready.py`)를 반영한다.
  - 문서와 실제 검증 범위 간 차이를 줄인다.

### 7) 원격/CI 정책 갭 정리

- 관련 파일
  - `docs/gardening/debt-register.md`
  - (선택) `docs/engineering/commit-automation.md`
- 목표
  - CI는 `./scripts/verify.sh` 중심이고 커밋 메시지/브랜치 정책은 로컬 강제라는 차이를 명시한다.
  - 필요 시 부채 항목으로 추적한다.

## 수정 시 필수 준수 사항

- 커밋 자동화 관련 정책 변경 시 같은 변경에서 문서를 함께 갱신한다.
- 한국어 커밋 메시지 규칙(설명/본문 포함)과 Conventional Commits 구조를 유지한다.
- `main` 직접 커밋 차단 기본값을 깨지 않는다.
- 우회 변수는 기본 경로가 아니라 예외 경로임을 문서 전반에서 유지한다.

## 제안 작업 순서

1. 정책 결정: "작은 수정 예외" 유지/제거 판단
2. `commit-automation.md` 우선 수정 (기준 문서 정리)
3. `exec-plans/README.md`, `local-development.md` 정합성 수정
4. `testing-strategy.md` 및 필요 시 부채 문서 업데이트
5. 검증 실행 및 결과 기록

## 검증 체크리스트

아래를 작업 완료 전에 실행한다.

```bash
./scripts/verify.sh
```

필요 시 메시지 검증을 수동 확인한다.

```bash
python3 scripts/check_commit_message.py <메시지_파일>
```

## 완료 조건 (Definition of Done)

- 정책 문서와 실제 스크립트 동작 사이의 모순이 없다.
- `local-development.md`만 봐도 커밋 자동화 실행 경로를 따라갈 수 있다.
- 우회 규칙의 사용 기준과 기록 방법이 문서로 고정되어 있다.
- 변경 후 하네스 검증(`./scripts/verify.sh`)을 통과한다.
