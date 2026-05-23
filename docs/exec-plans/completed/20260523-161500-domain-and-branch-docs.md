# 서비스 도메인 조사와 브랜치 명명 규칙 문서화

## 상태

완료

## 목표

- RVC Vocal To Voice 서비스 도메인, 핵심 워크플로, 권리 정책, 품질 평가 기준을 기획 문서로 정리한다.
- 작업 브랜치 이름이 작업 목적을 드러내도록 로컬 개발 및 커밋 자동화 문서에 명명 규칙을 추가한다.
- 문서 지도에서 새 기획 문서를 찾을 수 있게 한다.

## 단계

G0 개발 문서 정리.

## 관련 문서

- `docs/index.md`
- `docs/engineering/commit-automation.md`
- `docs/engineering/local-development.md`
- `planning/index.md`
- `planning/service-domain-research_ko.md`

## 영향 파일

- `docs/index.md`
- `docs/engineering/commit-automation.md`
- `docs/engineering/local-development.md`
- `docs/exec-plans/completed/**`
- `artifacts/runs/**`
- `planning/index.md`
- `planning/service-domain-research_ko.md`

## 아티팩트

- `artifacts/runs/20260523-161500-domain-and-branch-docs/run.md`

## 인수 기준

- 서비스 도메인 조사 문서가 대상 사용자, 워크플로, 도메인 객체, 권리 정책, 품질 평가, 리스크를 포함한다.
- `docs/index.md`와 `planning/index.md`에서 서비스 도메인 조사 문서로 연결된다.
- 커밋 자동화와 로컬 개발 문서가 `<kind>/<work-slug>` 브랜치 명명 규칙과 예시를 포함한다.
- 기본 하네스 검증이 통과한다.

## 구현 계획

1. 서비스 도메인 조사 문서를 작성한다.
2. 문서 지도에 새 기획 문서를 등록한다.
3. 커밋 자동화와 로컬 개발 문서에 브랜치 명명 규칙을 추가한다.
4. `./scripts/verify.sh`를 실행한다.

## 검증

```bash
./scripts/verify.sh
```

## 구현 담당

- Implementation Agent: Codex

## 테스트 담당

- Documentation Validation Agent

## 테스트 명령

```bash
./scripts/verify.sh
```

## 테스트 검증 결과

- 통과: `./scripts/verify.sh`

## 결정 기록

- 브랜치 이름은 기계적 임시 이름보다 작업 목적을 우선해 `<kind>/<work-slug>` 형식으로 문서화한다.
- 서비스 도메인 조사는 모델 실행 방법보다 권리 통제형 보컬 변환 워크플로의 추적성과 정책 gate를 우선한다.

## 위험

- 외부 정책과 플랫폼 규칙은 바뀔 수 있으므로 구현 단계에서 최신 정책 확인이 필요하다.
