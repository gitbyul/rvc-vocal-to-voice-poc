# 아키텍처

## 현재 상태

기존 POC 소스코드는 기준 구현으로 보지 않는다. 현재 저장소의 기준은 `planning/`의 기획 문서와 `docs/`의 하네스 문서다.

신규 구현은 `planning/phase-1-requirements_ko.md`의 1단계 제품 워크플로를 기준으로 새 경계를 잡아 시작한다.

## 목표 경계

1단계 개발은 다음 경계로 이동해야 한다.

```text
api/routes        FastAPI 요청과 응답 변환만 담당
services          동의, 정책, 감사, 추적성, 작업 오케스트레이션
engine_adapters   Supertonic SDK 래퍼와 모델 런타임 세부사항
models/schemas    Pydantic API 스키마와 도메인 레코드
storage           메타데이터, 파일, 생성 오디오, 감사 저장소
```

핵심 의존 방향은 단방향이다.

```text
api/routes -> services -> engine_adapters
api/routes -> models/schemas
services -> storage
services -> models/schemas
```

라우트 함수에 장기 비즈니스 규칙을 누적하지 않는다. 생성, 학습, 모델 생명주기, 동의, 감사 동작은 서비스 계층 뒤에 둔다.

## 불변식

- 음성 샘플, 보이스 모델, 생성 오디오, 품질 피드백은 민감 자산이다.
- 생성 결과는 행위자, 입력 해시, 모델, 모델 버전, 동의 근거, 생성 시각, 출력 아티팩트로 추적 가능해야 한다.
- 학습 또는 생성 경로는 동의, 소유권, 모델 상태, 정책, 감사 검사를 우회할 수 없다.
- 사용자에게 보이는 오류는 원본 엔진 예외나 로컬 파일시스템 세부사항을 노출하면 안 된다.
- 제품 워크플로를 모델 아티팩트 다운로드 없이 테스트할 수 있도록 엔진별 코드는 격리해야 한다.

## 기계적 강제

첫 하네스 계층은 의도적으로 얇게 유지한다.

- `scripts/guard_architecture.py`는 소스 구조가 생기면 AST 기반 검사를 수행한다.
- `scripts/validate_docs.py`는 필수 지식베이스 파일과 제품 키워드를 검증한다.
- `scripts/check_exec_plans.py`는 활성 실행 계획에 범위, 인수 기준, 검증 항목이 있는지 확인한다.
- `./scripts/verify.sh`는 에이전트가 작업 종료 전에 실행해야 하는 단일 진입점이다.

아키텍처 구조가 충분히 자리 잡으면 반복되는 경고를 실패 조건으로 승격한다.
