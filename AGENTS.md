# 에이전트 가이드

이 저장소는 RVC 기반 Vocal To Voice 학습 및 보컬 변환 시스템을 만들기 위한 POC 하네스입니다.

## 먼저 읽을 문서

- 하네스 문서 지도: `docs/index.md`
- 기획 문서 지도: `planning/index.md`
- 현재 제품 로드맵: `planning/mvp-roadmap_ko.md`
- Phase 1 요구사항: `planning/phase-1-requirements_ko.md`
- 아키텍처 규칙: `docs/engineering/architecture.md`
- 인터페이스 계약: `docs/engineering/interface-contracts.md`
- 커밋 자동화: `docs/engineering/commit-automation.md`
- 개인정보, 동의, 권리: `docs/operations/privacy-consent-rights.md`
- 활성 실행 계획: `docs/exec-plans/active/`
- 기술 부채: `docs/gardening/debt-register.md`

## 작업 규칙

- 이 파일은 짧게 유지한다. 오래 남길 프로젝트 지식은 `docs/` 또는 `planning/`에 둔다.
- 제품 의도와 요구사항은 `planning/`을 기준으로 확인한다.
- 제품 구현 코드는 `backend/`를 기준으로 확인한다.
- 아키텍처, 운영, 품질, 검증 규칙은 `docs/`를 기준으로 확인한다.
- 규모 있는 작업은 `docs/exec-plans/active/`의 실행 계획에서 시작한다.
- 동작, 인터페이스 계약, 아키텍처, 정책, 검증 방식이 바뀌면 같은 변경에서 문서도 갱신한다.
- 동의 기록, 음성 샘플, 보이스 모델, 변환 오디오, 감사 이벤트의 추적성을 보존한다.
- 동의, 소유권, 모델 상태, 정책, 감사 검사를 우회하는 음성 학습 또는 보컬 변환 경로를 추가하지 않는다.
- 문서만의 규칙보다 `scripts/`의 실행 가능한 검증을 우선한다.
- 커밋 메시지는 Conventional Commits 구조를 따르며 설명과 본문은 한국어로 작성한다.
- 기본적으로 `main` 직접 커밋을 피하고 작업 브랜치 또는 Git worktree에서 작업한다.
- 커밋 전에는 unstaged/untracked 변경을 남기지 않는다.
- 활성 실행 계획에는 `영향 파일` 섹션을 포함한다.

## 검증

작업을 끝내기 전에 하네스를 실행한다.

```bash
./scripts/verify.sh
```

선택 의존성이 없어 어떤 검사를 실행할 수 없으면 최종 응답이나 실행 계획에 기록한다.

커밋은 가능하면 다음 명령으로 수행한다.

```bash
./scripts/harness_commit.sh "docs(harness): 한국어 커밋 설명"
```
