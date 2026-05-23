# 아키텍처

## 현재 상태

기존 POC 소스코드는 기준 구현으로 보지 않는다. 현재 저장소의 기준은 `planning/`의 기획 문서와 `docs/`의 하네스 문서다.

신규 구현은 `planning/phase-1-requirements_ko.md`의 1단계 제품 워크플로를 기준으로 새 경계를 잡아 시작한다.

## 기술 선택 상태

현재 제품 구현 기술은 정해지지 않았다. 웹 프레임워크, 인터페이스 방식, 런타임 언어, 저장소, 작업 큐, 모델 서빙 방식, 배포 방식은 별도 기술 결정 문서가 생기기 전까지 미정이다.

이 문서는 특정 기술을 지시하지 않고, 어떤 기술을 선택하더라도 유지해야 하는 경계와 불변식을 정의한다.

## 목표 경계

1단계 개발은 다음 경계로 이동해야 한다.

```text
interface         외부 요청과 응답 또는 명령 입력/출력 변환
application       동의, 정책, 감사, 추적성, 작업 오케스트레이션
model_runtime     RVC/오디오 모델 호출, 추론, 모델 아티팩트 처리
domain            도메인 엔티티, 상태값, 정책 규칙
storage           메타데이터, 파일, 변환 오디오, 감사 저장소
```

핵심 의존 방향은 단방향이다.

```text
interface -> application -> model_runtime
interface -> domain
application -> storage
application -> domain
```

인터페이스 계층에 장기 비즈니스 규칙을 누적하지 않는다. 학습, 보컬 변환, 모델 생명주기, 동의, 감사 동작은 애플리케이션 계층 뒤에 둔다.


## FastAPI 기준 앱 구조

FastAPI를 1단계 구현 인터페이스로 선택할 경우, 공식 FastAPI의 큰 애플리케이션 구조를 따르되 이 저장소의 계층 경계를 우선한다. FastAPI의 `APIRouter`, dependency injection, `lifespan`, `TestClient`는 인터페이스 조립 도구로만 사용하고, 동의, 정책, 감사, 작업 오케스트레이션 규칙은 `application`과 `domain` 뒤에 둔다.

상세 프로젝트 기본 구조는 `docs/engineering/project-foundation.md`를 기준으로 한다.

권장 초기 구조는 다음이다.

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
      use_cases/
    storage/
      __init__.py
      models/
      repositories/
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
  integration/
```

`main.py`는 `create_app()`을 가져와 ASGI 앱을 노출하는 얇은 진입점으로 둔다. `app_factory.py`는 FastAPI 인스턴스 생성, `lifespan` 연결, 최상위 router 등록을 담당한다. `api/`는 HTTP request/response, dependency wiring, OpenAPI tag만 다루며 장기 비즈니스 규칙을 담지 않는다.

## 설정 관리

설정은 `core/config.py`에 둔다. FastAPI 공식 설정 문서의 패턴처럼 `pydantic-settings`의 `BaseSettings`를 사용하고, `get_settings()` dependency는 `functools.lru_cache`로 캐시한다.

원칙:

- 모듈 import 시점에 환경별 설정 객체를 전역으로 즉시 생성하지 않는다.
- API, DB, storage, model runtime 설정은 `Settings`로 모으되 secret 값은 로그와 오류 응답에 노출하지 않는다.
- 테스트는 `app.dependency_overrides` 또는 fixture로 `get_settings()`를 대체한다.
- 환경 변수 이름, 기본값, 필수 여부는 `Settings` 타입으로 드러나야 한다.

초기 설정 그룹은 다음을 포함한다.

- 앱 이름과 실행 환경
- API prefix와 CORS 허용 범위
- database URL
- 파일 저장소 root 또는 bucket 정보
- 작업 큐와 model runtime stub/real 선택값
- 감사 로그 보존 정책의 최소 설정

## DB 연결과 세션 경계

DB 연결은 `core/database.py`에서 생성한다. SQLAlchemy 2.0 기준으로 `create_engine()` 또는 async driver를 선택한 뒤, `sessionmaker`를 통해 request/use case 단위 세션을 생성한다.

초기 POC는 동시성 요구와 선택 driver가 확정되기 전까지 sync SQLAlchemy 세션으로 시작할 수 있다. async DB driver를 선택하면 API 함수가 async라는 이유만으로 세션까지 암묵적으로 섞지 말고, `AsyncEngine`, `async_sessionmaker`, repository 구현을 한 번에 맞춘다.

원칙:

- DB 세션은 FastAPI dependency로 주입하되, commit/rollback 책임은 application use case 또는 명시적 unit-of-work 경계에 둔다.
- router가 직접 ORM model을 조작하지 않는다.
- repository는 SQLAlchemy 세션을 받아 persistence 세부사항을 캡슐화한다.
- 요청 실패 시 rollback과 session close가 보장되어야 한다.
- 테스트에서는 DB 세션 dependency를 test database 또는 transaction fixture로 대체한다.

## SQLAlchemy와 Alembic

ORM 모델은 `storage/models/`에 둔다. SQLAlchemy 2.0의 typed declarative mapping을 기준으로 `DeclarativeBase`, `Mapped`, `mapped_column`을 사용한다. 도메인 엔티티와 ORM 모델은 같은 객체로 시작하지 않는다. 초기에는 중복이 조금 생기더라도 API schema, domain entity, ORM model을 분리해 정책과 persistence가 서로 새지 않게 한다.

Alembic은 저장소 루트의 `alembic/`과 `alembic.ini`를 기준으로 둔다. `alembic/env.py`는 애플리케이션의 `Base.metadata`를 `target_metadata`로 연결해 autogenerate를 사용할 수 있게 한다. database URL은 `alembic.ini`에 고정 secret으로 두지 않고 `Settings` 또는 환경 변수에서 읽도록 조정한다.

원칙:

- 모든 영속 테이블 변경은 Alembic revision으로 기록한다.
- migration은 도메인 정책 변경과 별도로 검토 가능해야 한다.
- autogenerate 결과는 그대로 신뢰하지 않고 column type, nullable, index, constraint, enum 변경을 검토한다.
- 동의, 샘플, 모델, 작업, 생성 오디오, 감사 이벤트 테이블은 추적성 제약을 우선한다.
- migration 실행은 기본 하네스 검증과 분리하되, schema drift 검사는 이후 자동화 후보로 둔다.

## 테스트 기본 골격

테스트는 pytest를 기준으로 한다. FastAPI 공식 테스트 방식에 따라 API 테스트는 `TestClient` 또는 async client fixture를 사용하고, 설정과 DB 세션, storage, model runtime은 dependency override로 교체한다.

권장 구조:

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

`tests/conftest.py`는 다음 fixture를 제공한다.

- test settings
- FastAPI app 또는 client
- DB engine/session 또는 transaction-scoped session
- temporary file storage root using `tmp_path`
- fake model runtime
- fake vocal separation runtime
- audit event collector 또는 test repository

우선순위:

1. domain 정책 테스트: 동의, 모델 상태, 소유권, 다운로드 정책
2. application use case 테스트: 학습 작업 생성, 변환 작업 생성, 실패 기록, 감사 이벤트
3. API integration 테스트: request/response, dependency override, 인증/권한 stub
4. storage 테스트: repository persistence와 migration 적용 상태
5. model runtime 테스트: 실제 RVC 다운로드 없는 adapter contract test

기본 검증은 실제 모델 다운로드, GPU, 외부 object storage, 외부 DB에 의존하면 안 된다.

## 참고한 공식 문서

- FastAPI Bigger Applications, APIRouter, Dependencies, Settings, Lifespan, Testing
- SQLAlchemy 2.0 ORM sessionmaker, DeclarativeBase, Session context manager
- Alembic tutorial, migration environment, autogenerate target_metadata
- pytest fixtures, conftest.py, tmp_path, monkeypatch

## 불변식

- 음성 샘플, 보이스 모델, 원본 오디오, 변환 오디오, 품질 피드백은 민감 자산이다.
- 변환 결과는 행위자, 입력 오디오 해시, 모델, 모델 버전, 동의 근거, 생성 시각, 출력 아티팩트로 추적 가능해야 한다.
- 학습 또는 보컬 변환 경로는 동의, 소유권, 모델 상태, 정책, 감사 검사를 우회할 수 없다.
- 사용자에게 보이는 오류는 원본 모델 실행 오류나 로컬 파일시스템 세부사항을 노출하면 안 된다.
- 제품 워크플로를 실제 모델 아티팩트 다운로드 없이 테스트할 수 있도록 모델 실행 코드는 격리해야 한다.

## 기계적 강제

첫 하네스 계층은 의도적으로 얇게 유지한다.

- `scripts/guard_architecture.py`는 소스 구조가 생기면 AST 기반 검사를 수행한다.
- `scripts/validate_docs.py`는 필수 지식베이스 파일과 제품 키워드를 검증한다.
- `scripts/check_exec_plans.py`는 활성 실행 계획에 범위, 인수 기준, 검증 항목이 있는지 확인한다.
- `./scripts/verify.sh`는 에이전트가 작업 종료 전에 실행해야 하는 단일 진입점이다.

아키텍처 구조가 충분히 자리 잡으면 반복되는 경고를 실패 조건으로 승격한다.
