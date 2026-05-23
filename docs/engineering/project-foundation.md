# 프로젝트 기본 구조

## 상태

초기 구현 기준. 실제 제품 구현 파일의 기본 골격은 `src/rvc_vocal_to_voice/`, `alembic/`, `tests/`, `pyproject.toml`에 생성되어 있다.

이 문서는 FastAPI 기반 RVC Vocal To Voice POC를 구현할 때 사용할 프로젝트 기본 구조를 정의한다. 기준은 `docs/engineering/architecture.md`의 계층 경계와 `planning/phase-1-requirements_ko.md`의 Phase 1 워크플로다.

## 목표

- FastAPI 앱 구조를 하네스의 계층 경계에 맞춘다.
- 설정, DB 연결, SQLAlchemy ORM, Alembic migration, 테스트 fixture의 기본 위치를 정한다.
- 동의, 소유권, 모델 상태, 정책, 감사 검사를 우회하지 않는 구조를 만든다.
- 실제 RVC 모델 다운로드 없이 기본 검증과 테스트가 가능하게 한다.

## 전체 구조

초기 구현 파일 구조는 다음이다.

```text
src/
  rvc_vocal_to_voice/
    __init__.py
    main.py
    app_factory.py
    core/
      __init__.py
      config.py
      database.py
      lifespan.py
      errors.py
    api/
      __init__.py
      router.py
      dependencies.py
      v1/
        __init__.py
        router.py
        health.py
        consents.py
        voice_datasets.py
        training_jobs.py
        voice_models.py
        input_audio.py
        separation_jobs.py
        conversion_jobs.py
        generated_audio.py
        feedback.py
        admin.py
    schemas/
      __init__.py
      common.py
      consents.py
      voice_datasets.py
      jobs.py
      voice_models.py
      audio.py
      feedback.py
    domain/
      __init__.py
      entities.py
      enums.py
      policies.py
      errors.py
    application/
      __init__.py
      services/
        consent_service.py
        voice_dataset_service.py
        training_service.py
        conversion_service.py
        audit_service.py
      use_cases/
        create_training_job.py
        create_conversion_job.py
        submit_feedback.py
    storage/
      __init__.py
      models/
        __init__.py
        base.py
        consent.py
        voice_dataset.py
        job.py
        voice_model.py
        artifact.py
        audit_event.py
      repositories/
        __init__.py
        consents.py
        voice_datasets.py
        jobs.py
        voice_models.py
        artifacts.py
        audit_events.py
      file_store.py
    model_runtime/
      __init__.py
      rvc_runtime.py
      vocal_separation.py
      audio_probe.py
alembic/
  env.py
  script.py.mako
  versions/
tests/
  conftest.py
  unit/
    domain/
    application/
  integration/
    api/
    storage/
```

루트에는 패키지와 개발 의존성을 선언하는 `pyproject.toml`, Alembic 설정 파일인 `alembic.ini`를 둔다. 기본 로컬 DB와 storage 산출물은 `var/` 아래에 생성하되, `.gitignore`로 런타임 산출물을 제외하고 `var/.gitkeep`만 추적한다.

현재 구현 범위:

- FastAPI 앱 factory, lifespan, v1 router, health endpoint
- pydantic-settings 기반 설정 객체
- SQLAlchemy sync engine/session factory와 dependency
- 핵심 추적성 ORM model 골격
- Alembic migration 환경
- domain policy guard의 최소 테스트와 health API 테스트
- 실제 RVC, 보컬 분리, 오디오 분석 adapter는 fake runtime으로만 제공

## FastAPI 앱 구조

`src/rvc_vocal_to_voice/main.py`는 ASGI 앱만 노출한다.

```python
from rvc_vocal_to_voice.app_factory import create_app

app = create_app()
```

`app_factory.py`는 FastAPI 인스턴스 생성, lifespan 등록, router 조립만 담당한다. endpoint 구현, 정책 판단, DB 조작을 넣지 않는다.

```python
from fastapi import FastAPI

from rvc_vocal_to_voice.api.router import api_router
from rvc_vocal_to_voice.core.lifespan import lifespan


def create_app() -> FastAPI:
    app = FastAPI(title="RVC Vocal To Voice POC", lifespan=lifespan)
    app.include_router(api_router, prefix="/api")
    return app
```

router 구조는 다음 원칙을 따른다.

- `api/router.py`: 전체 API router 조립
- `api/v1/router.py`: v1 router 조립
- `api/v1/*.py`: resource별 endpoint
- `api/dependencies.py`: 설정, DB session, actor, service dependency 연결
- `schemas/`: HTTP request/response schema

router는 application service 또는 use case를 호출한다. router가 ORM model을 직접 조작하거나 동의, 정책, 감사 규칙을 직접 구현하지 않는다.

## 설정 관리

설정은 `core/config.py`에서 관리한다.

원칙:

- `pydantic-settings`의 `BaseSettings`를 사용한다.
- `get_settings()`는 `functools.lru_cache`로 캐시한다.
- 모듈 import 시점에 환경별 설정 객체를 즉시 생성하지 않는다.
- 테스트에서는 dependency override 또는 fixture로 설정을 교체한다.
- secret 값은 로그, 오류 응답, OpenAPI 예시에 노출하지 않는다.

초기 설정 필드:

```text
app_name
environment
api_prefix
database_url
storage_root
model_runtime_mode: fake | local
allow_downloads
cors_origins
audit_retention_days
```

## DB 연결

DB 연결은 `core/database.py`에 둔다.

초기 POC는 sync SQLAlchemy 세션으로 시작할 수 있다. async driver를 선택하면 `AsyncEngine`, `async_sessionmaker`, async repository를 함께 도입한다.

원칙:

- `create_engine()`과 `sessionmaker`는 설정에서 database URL을 받아 생성한다.
- request별 session은 FastAPI dependency로 제공한다.
- session close와 rollback은 dependency 또는 unit-of-work 경계에서 보장한다.
- commit 책임은 router가 아니라 application use case 또는 unit-of-work가 가진다.
- repository는 SQLAlchemy session을 받아 persistence 세부사항을 감춘다.

## SQLAlchemy ORM

ORM model은 `storage/models/`에 둔다.

원칙:

- SQLAlchemy 2.0 typed declarative mapping을 기준으로 한다.
- `DeclarativeBase`, `Mapped`, `mapped_column`을 사용한다.
- domain entity, API schema, ORM model을 분리한다.
- 추적성 필드는 nullable을 신중하게 제한한다.
- 동의, voice dataset, job, voice model, artifact, audit event는 초기 핵심 테이블이다.

초기 model 파일 분리:

```text
storage/models/base.py
storage/models/consent.py
storage/models/voice_dataset.py
storage/models/job.py
storage/models/voice_model.py
storage/models/artifact.py
storage/models/audit_event.py
```

## Alembic

Alembic은 저장소 루트에 둔다.

```text
alembic.ini
alembic/
  env.py
  script.py.mako
  versions/
```

원칙:

- `alembic/env.py`는 `storage.models.base.Base.metadata`를 `target_metadata`로 연결한다.
- database URL은 `alembic.ini`에 secret으로 고정하지 않고 환경 변수 또는 `Settings`에서 읽는다.
- 모든 영속 schema 변경은 Alembic revision으로 남긴다.
- autogenerate 결과는 사람이 검토한 뒤 반영한다.
- enum, index, unique constraint, foreign key, nullable 변경을 반드시 확인한다.

## 테스트 기본 골격

테스트는 pytest를 기준으로 한다.

```text
tests/
  conftest.py
  unit/
    domain/
    application/
  integration/
    api/
    storage/
```

`tests/conftest.py`의 기본 fixture:

- test settings
- FastAPI app
- TestClient 또는 async client
- test DB engine/session
- transaction-scoped session
- `tmp_path` 기반 temporary storage root
- fake model runtime
- fake vocal separation runtime
- audit event collector 또는 test audit repository

우선순위:

1. domain 정책 테스트: 동의, 모델 상태, 소유권, 다운로드 정책
2. application use case 테스트: 학습 작업 생성, 변환 작업 생성, 실패 기록, 감사 이벤트
3. API integration 테스트: request/response, dependency override, 인증/권한 stub
4. storage 테스트: repository persistence와 migration 적용 상태
5. model runtime adapter contract test: 실제 RVC 다운로드 없는 fake runtime 기준

## 하네스 작업 규칙

프로젝트 기본 구조를 실제 코드로 생성할 때는 다음 순서를 따른다.

1. `docs/exec-plans/active/`에 실행 계획을 만든다.
2. `영향 파일`에 `src/**`, `tests/**`, `alembic/**`, `pyproject.toml`, `.env.example` 등 변경 범위를 명시한다.
3. `artifacts/runs/**/run.md` 실행 기록을 연결한다.
4. 실제 모델 다운로드, GPU 실행, 외부 DB 연결을 기본 검증에 넣지 않는다.
5. `./scripts/verify.sh`가 통과해야 한다.
6. 코드가 추가되면 pytest 명령을 `테스트 명령`에 기록한다.
7. 문서, 인터페이스 계약, 검증 방식이 바뀌면 같은 변경에서 관련 문서를 갱신한다.

## 인수 기준

프로젝트 기본 구조 구현은 다음을 만족해야 한다.

- `src/rvc_vocal_to_voice/main.py`에서 ASGI app을 import할 수 있다.
- `/api/v1/health` 또는 동등한 health endpoint가 테스트 가능하다.
- `Settings`를 테스트에서 override할 수 있다.
- DB session dependency를 테스트 DB로 교체할 수 있다.
- ORM base metadata가 Alembic `target_metadata`에 연결되어 있다.
- Alembic revision 생성 경로가 문서화되어 있다.
- 기본 API 테스트가 실제 RVC 모델, GPU, 외부 object storage 없이 실행된다.
- 동의, 정책, 모델 상태, 감사 검사를 우회하는 route가 없다.

## 검증

문서 단계 검증:

```bash
./scripts/verify.sh
```

구현이 추가된 뒤 예상 검증:

```bash
python -m pytest
./scripts/verify.sh
```

선택 의존성이나 외부 서비스가 필요한 검사는 기본 검증과 분리하고, 실행 계획의 `테스트 검증 결과`에 실행 가능 여부를 기록한다.
