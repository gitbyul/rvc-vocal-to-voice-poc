# 하네스 문서 지도

이 디렉터리는 에이전트 우선 개발을 위한 하네스 지식베이스다. 제품 기획 원문은 `planning/`에 두고, `docs/`는 구현, 운영, 품질, 검증, 실행 계획을 관리한다.

## 기획 문서

- 기획 문서 지도: `../planning/index.md`
- MVP 로드맵: `../planning/mvp-roadmap_ko.md`
- 1단계 요구사항: `../planning/phase-1-requirements_ko.md`
- IA 로드맵: `../planning/ia-roadmap_ko.md`
- 서비스 도메인 조사: `../planning/service-domain-research_ko.md`
- 모델/기술 후보 조사는 `planning/index.md`에 등록된 최신 기획 문서를 따른다.
- 개발 실행 문서 지도: `../planning/development/index.md`
- Vocal To Voice 시스템 설명: `../planning/development/vocal-to-voice-system-guide_ko.md`
- 백엔드 개발 작업 원문: `../planning/development/vocal-to-voice-backend-development-plan_ko.md`
- 단계별 작업 문서: `../planning/development/steps/`

영문 기획 문서는 같은 파일명에서 `_ko`가 빠진 동반 문서로 관리한다.

## 엔지니어링

- `engineering/architecture.md`: 현재 아키텍처, 목표 경계, 아키텍처 가드레일
- `engineering/project-foundation.md`: FastAPI, 설정, DB, Alembic, 테스트 기본 구조
- `engineering/interface-contracts.md`: 현재 인터페이스 계약 상태와 1단계 요구사항 대비 차이
- `engineering/commit-automation.md`: 커밋 메시지, Git hook, 작업 브랜치 정책
- `engineering/test-and-merge-automation.md`: 독립 테스트 담당과 자동 병합 정책
- `engineering/pr-automation.md`: PR 생성, 리뷰어 지정, 스쿼시 머지 정책
- `engineering/artifact-tracking.md`: 작업 로그, 이미지, 오디오, 실행 기록 추적 정책
- `engineering/data-model.md`: 동의, 샘플, 모델, 작업, 변환 오디오, 피드백, 감사 이벤트의 공통 용어
- `engineering/local-development.md`: 로컬 실행과 검증 명령
- `engineering/testing-strategy.md`: 테스트 계층과 우선순위
- `engineering/codex-skills.md`: PM/기획자용 Codex 스킬 사용 가이드

## 운영

- `operations/privacy-consent-rights.md`: 개인정보, 동의, 권리, 추적성 규칙
- `operations/security.md`: 보안 기준과 단기 보완점
- `operations/reliability.md`: 모델 실행, 생성, 상태 확인의 신뢰성 기준
- `operations/observability.md`: 로그, 메트릭, 트레이스, 감사 신호

## 품질

- `quality/product-quality.md`: 1단계 제품 품질 기준
- `quality/voice-conversion-quality-evaluation.md`: 보컬 변환 품질 평가 기준

## 실행 계획과 문서 관리

- `decisions/README.md`: 장기 아키텍처 결정 기록 작성 규칙
- `exec-plans/README.md`: 실행 계획 작성 형식
- `exec-plans/active/`: 현재 진행 중인 실행 계획
- `exec-plans/completed/`: 완료된 실행 계획과 최종 검증 기록
- `gardening/debt-register.md`: 알려진 기술 부채와 해소 조건
- `gardening/doc-gardening.md`: 문서와 코드의 동기화 규칙

## 기본 검증 명령

```bash
./scripts/verify.sh
```

이 명령은 문서 검증, 아키텍처 가드레일, 실행 계획 검증을 수행한다. 제품 구현 기술이 정해지면 해당 기술에 맞는 테스트를 별도로 연결한다.
