# Backend 코드 영역 분리

## 상태

완료

## 목표

- 루트에 흩어진 제품 코드 영역을 `backend/` 아래로 이동해 코드 확인 경계를 명확히 한다.
- 하네스 검증 진입점은 루트의 `./scripts/verify.sh`로 유지한다.
- 문서와 검증 스크립트의 경로 계약을 새 구조와 맞춘다.

## 단계

- 1단계 코드 영역 분리.

## 관련 문서

- `docs/index.md`
- `docs/engineering/architecture.md`
- `docs/engineering/project-foundation.md`
- `docs/engineering/testing-strategy.md`
- `docs/engineering/commit-automation.md`

## 영향 파일

- `README.md`
- `AGENTS.md`
- `.github/workflows/verify.yml`
- `.gitignore`
- `backend/**`
- `src/**`
- `tests/**`
- `alembic/**`
- `alembic.ini`
- `pyproject.toml`
- `docs/**`
- `planning/**`
- `scripts/**`
- `artifacts/runs/**`

## 아티팩트

- `artifacts/runs/20260523-171115-backend-code-layout/run.md`

## 인수 기준

- 제품 코드 관련 파일이 `backend/` 아래로 이동한다.
- 루트 README가 제품 코드, 하네스 검증, 기획 문서, 엔지니어링 문서 위치를 안내한다.
- `./scripts/verify.sh`가 루트에서 실행되며 backend 기준 Python 검증을 수행한다.
- 문서의 주요 코드 경로 예시가 `backend/` 기준으로 갱신된다.

## 구현 계획

1. 현재 경로 참조와 검증 명령을 확인한다.
2. `src/`, `tests/`, `alembic/`, `alembic.ini`, `pyproject.toml`을 `backend/`로 이동한다.
3. 검증 스크립트, CI, 문서, README를 새 구조에 맞춘다.
4. `./scripts/verify.sh`와 backend pytest를 실행한다.

## 검증

```bash
./scripts/verify.sh
cd backend && ../.venv/bin/python -m pytest
```

## 구현 담당

- Implementation Agent: Codex

## 테스트 담당

- Test Agent: Codex CLI verification

## 테스트 명령

```bash
./scripts/verify.sh
cd backend && ../.venv/bin/python -m pytest
```

## 테스트 검증 결과

- 통과: `./scripts/verify.sh`
- 통과: `cd backend && ../.venv/bin/python -m pytest` (6 tests)

## 결정 기록

- 하네스 자체(`scripts/`, `githooks/`, `artifacts/`)는 이번 변경에서 루트에 유지한다.
- 하네스 검증 진입점은 루트 `./scripts/verify.sh`로 유지한다.

## 위험

- 경로 기반 검사와 문서 링크가 누락되면 검증 또는 커밋 하네스가 실패할 수 있다.
