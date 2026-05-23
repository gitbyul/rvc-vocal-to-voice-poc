# 프로젝트 기본 구조 구현

## 상태

완료

## 목표

- 문서로 정의된 FastAPI 기반 프로젝트 기본 구조를 실제 제품 구현 파일로 생성한다.
- 설정, DB 연결, SQLAlchemy ORM, Alembic, 테스트 기본 골격을 추가한다.
- 실제 RVC 모델 다운로드 없이 health endpoint와 정책 guard 테스트가 가능한 상태를 만든다.

## 단계

G1 구현 착수 전 foundation 생성.

## 관련 문서

- `docs/index.md`
- `docs/engineering/architecture.md`
- `docs/engineering/project-foundation.md`
- `docs/engineering/testing-strategy.md`
- `planning/development/index.md`

## 영향 파일

- `pyproject.toml`
- `.gitignore`
- `var/.gitkeep`
- `alembic.ini`
- `alembic/**`
- `src/**`
- `tests/**`
- `docs/engineering/project-foundation.md`
- `docs/exec-plans/active/**`
- `artifacts/runs/**`

## 아티팩트

- `artifacts/runs/20260523-162900-project-foundation-implementation/run.md`

## 인수 기준

- `src/rvc_vocal_to_voice/`에 FastAPI 앱, API router, 설정, DB, domain, application, storage, model runtime 기본 모듈이 존재한다.
- `alembic/`과 `alembic.ini`가 SQLAlchemy metadata를 기준으로 migration 환경을 제공한다.
- `tests/`에 health API와 domain policy guard의 최소 테스트가 있다.
- 실제 모델 다운로드, GPU, 외부 DB, 외부 object storage 없이 기본 하네스 검증이 통과한다.
- 선택 의존성이 없어 실행하지 못한 추가 검증은 실행 기록과 최종 응답에 남긴다.

## 구현 계획

1. FastAPI 앱 factory, lifespan, router, health endpoint를 만든다.
2. pydantic-settings 설정과 SQLAlchemy session dependency를 만든다.
3. domain policy, ORM model, repository, fake runtime 골격을 만든다.
4. Alembic 환경과 pytest fixture/test 골격을 만든다.
5. 프로젝트 기본 구조 문서를 초기 구현 기준으로 갱신한다.
6. `./scripts/verify.sh`와 가능한 정적 검증을 실행한다.

## 검증

```bash
./scripts/verify.sh
```

추가 확인:

```bash
python3 -m py_compile $(find src tests -name '*.py' -print)
python3 -m pytest
alembic current
```

## 구현 담당

- Implementation Agent: Codex

## 테스트 담당

- Test Agent: Foundation Verification

## 테스트 명령

```bash
./scripts/verify.sh
```

## 테스트 검증 결과

- 통과: `.venv/bin/python -m pytest` (6 tests)
- 통과: `.venv/bin/alembic current`
- 통과: `./scripts/verify.sh`
- 통과: `python3 -m py_compile $(find src tests -name '*.py' -print)`

## 결정 기록

- 초기 제품 코드는 FastAPI sync router와 SQLAlchemy sync session으로 시작한다.
- 실제 RVC, 보컬 분리, 오디오 분석은 외부 다운로드 없이 fake runtime adapter로만 둔다.
- 모델 학습/변환 API의 실제 동작은 다음 단계에서 application use case와 정책 gate를 붙이며 확장한다.

## 위험

- 제품 의존성은 `.venv/`에 설치해 검증했다. `.venv/`는 Git에 포함하지 않는다.
- 모델 학습/변환 API는 아직 policy gate와 persistence use case가 붙지 않은 골격 상태다.
