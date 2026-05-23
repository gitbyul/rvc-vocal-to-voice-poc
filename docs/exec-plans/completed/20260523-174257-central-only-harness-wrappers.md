# 중앙 원본 전용 하네스 wrapper 전환

## 상태

완료

## 목표

- 하네스 시스템과 범용 PM 스킬의 공통 원본은 `codex-project-harness`에만 둔다.
- 현재 프로젝트에는 중앙 하네스를 호출하는 wrapper/config와 RVC 전용 스킬만 남긴다.
- 프로젝트 전용 검증 스크립트는 유지한다.

## 단계

- 공통 원본 로컬 복사본 제거.

## 관련 문서

- `README.md`
- `AGENTS.md`
- `docs/engineering/codex-skills.md`
- `docs/engineering/commit-automation.md`
- `docs/exec-plans/README.md`

## 영향 파일

- `.codex-harness.yml`
- `.codex/skills/**`
- `.github/workflows/verify.yml`
- `githooks/**`
- `scripts/**`
- `docs/engineering/codex-skills.md`
- `docs/exec-plans/active/**`
- `docs/exec-plans/completed/**`
- `artifacts/runs/**`

## 아티팩트

- `artifacts/runs/20260523-174257-central-only-harness-wrappers/run.md`

## 인수 기준

- 범용 PM 스킬은 현재 프로젝트의 `.codex/skills/`에서 제거되고 RVC 전용 스킬만 남는다.
- 하네스 공통 스크립트의 로컬 복사본은 제거되고 wrapper/config만 남는다.
- `./scripts/verify.sh`는 중앙 하네스의 `verify.sh`를 호출한다.
- 커밋 하네스 wrapper가 중앙 `harness_commit.sh`를 호출할 수 있다.
- Git hook wrapper가 중앙 hook을 호출할 수 있다.
- `./scripts/verify.sh`가 통과한다.

## 구현 계획

1. 중앙 원본과 프로젝트 전용 파일을 구분한다.
2. scripts/githooks/workflow를 중앙 호출 wrapper로 바꾼다.
3. 범용 PM 스킬 로컬 복사본을 제거한다.
4. 검증을 실행하고 결과를 기록한다.

## 검증

```bash
./scripts/verify.sh
```

## 구현 담당

- Implementation Agent: Codex

## 테스트 담당

- Test Agent: Codex CLI verification

## 테스트 명령

```bash
./scripts/verify.sh
```

## 테스트 검증 결과

- 통과: `/Users/abyul/Desktop/project/codex-project-harness/installer/validate.sh`
- 통과: `/Users/abyul/Desktop/project/codex-project-harness/installer/update.sh /Users/abyul/Desktop/project/rvc-vocal-to-voice-poc`
- 통과: `./scripts/verify.sh`

## 결정 기록

- 프로젝트에는 중앙 호출 wrapper와 프로젝트 전용 검증만 남긴다.
- 범용 PM 스킬은 중앙 원본에서 관리하고 프로젝트에는 RVC 전용 스킬만 유지한다.
- 프로젝트별 문서 검증 스크립트(`validate_docs.py`, `check_development_docs.py`)와 `project_verify.sh`는 프로젝트 전용 파일로 유지한다.
- 중앙 하네스 커밋: `6614770 refactor: 프로젝트 wrapper 방식으로 하네스를 전환`.

## 위험

- 중앙 하네스 경로가 없으면 wrapper가 실패한다.
