# 하네스 문서 지도

이 디렉터리는 에이전트 우선 개발을 위한 하네스 지식베이스다. 제품 기획 원문은 `planning/`에 두고, `docs/`는 구현, 운영, 품질, 검증, 실행 계획을 관리한다.

## 기획 문서

- 기획 문서 지도: `../planning/index.md`
- MVP 로드맵: `../planning/mvp-roadmap_ko.md`
- Phase 1 요구사항: `../planning/phase-1-requirements_ko.md`
- Phase 2 요구사항: `../planning/phase-2-requirements_ko.md`
- IA 로드맵: `../planning/ia-roadmap_ko.md`

영문 기획 문서는 같은 파일명에서 `_ko`가 빠진 동반 문서로 관리한다.

## 엔지니어링

- `engineering/architecture.md`: 현재 아키텍처, 목표 경계, 아키텍처 가드레일
- `engineering/api-contracts.md`: 현재 API 계약과 1단계 요구사항 대비 차이
- `engineering/data-model.md`: 동의, 샘플, 모델, 작업, 생성 오디오, 피드백, 감사 이벤트의 공통 용어
- `engineering/local-development.md`: 로컬 실행과 검증 명령
- `engineering/testing-strategy.md`: 테스트 계층과 우선순위

## 운영

- `operations/privacy-consent-rights.md`: 개인정보, 동의, 권리, 추적성 규칙
- `operations/security.md`: 보안 기준과 단기 보완점
- `operations/reliability.md`: 엔진 시작, 생성, 헬스체크의 신뢰성 기준
- `operations/observability.md`: 로그, 메트릭, 트레이스, 감사 신호

## 품질

- `quality/product-quality.md`: 1단계 제품 품질 기준
- `quality/tts-quality-evaluation.md`: 음성 품질 평가 기준

## 실행 계획과 문서 관리

- `exec-plans/README.md`: 실행 계획 작성 형식
- `exec-plans/active/`: 현재 진행 중인 실행 계획
- `exec-plans/completed/`: 완료된 실행 계획과 최종 검증 기록
- `gardening/debt-register.md`: 알려진 기술 부채와 해소 조건
- `gardening/doc-gardening.md`: 문서와 코드의 동기화 규칙

## 기본 검증 명령

```bash
./scripts/verify.sh
```

이 명령은 문법 검사, 문서 검증, 아키텍처 가드레일, 실행 계획 검증, 선택적 테스트 실행을 수행한다.
