# Codex PM 기획 스킬 사용 가이드

이 문서는 PM/기획자가 Codex CLI 또는 Codex App에서 제품 문서를 보완할 때 사용할 프로젝트 스킬을 설명한다.

## 목적

- `planning/`의 제품 의도, 요구사항, IA, 로드맵을 더 명확한 PM 산출물로 개선한다.
- RVC 보컬 변환 제품의 특수한 제약인 권리, 동의, 품질, 추적성을 문서 작성 시 빠뜨리지 않는다.
- 범용 PM 스킬과 프로젝트 특화 스킬을 함께 사용해 PRD, 사용자 스토리, 인수 기준을 만든다.

## 위치

- 범용 PM 스킬 중앙 원본: `/Users/abyul/Desktop/project/codex-project-harness/skills/generic-pm/`
- 프로젝트 로컬 스킬 wrapper 및 RVC 프로젝트 특화 스킬: `.codex/skills/`
- 프로젝트 하네스 설정: `.codex-harness.yml`
- 로컬 Codex 전역 설치 위치: `${CODEX_HOME:-$HOME/.codex}/skills`

공유 범용 PM 스킬 원본은 중앙 하네스 저장소에만 둔다. 이 프로젝트의 범용 PM 스킬 파일은 중앙 원본 경로를 가리키는 얇은 wrapper이며, 다음 명령으로 최신 wrapper와 하네스 설정을 갱신한다.

```bash
/Users/abyul/Desktop/project/codex-project-harness/installer/update.sh .
./scripts/harness_status.sh --check
```

중앙 하네스 0.5.0부터 프로젝트 wrapper에는 초기 저장소의 `main` 브랜치 보장 helper와 GitHub CLI 설치 helper가 포함된다.

```bash
./scripts/ensure_main_branch.sh
./scripts/install_github_cli.sh --dry-run
```

프로젝트 루트에서 Codex가 스킬을 자동 인식하지 못하는 환경이라면 `.codex/skills/`의 wrapper와 프로젝트 특화 스킬을 전역 스킬 디렉터리에 동기화한다. 범용 PM 스킬의 실제 지침은 wrapper에 기록된 중앙 원본을 열어 따른다.

## 제공 스킬

### 범용 PM 스킬

- `product-discovery-synthesis`: 리서치, 인터뷰, 피드백, 이해관계자 메모를 문제, 사용자, JTBD, 가정, 기회 영역으로 정리한다.
- `prd-development`: 문제, 사용자, 솔루션, 성공 기준, 범위, 의존성, 리스크를 묶어 PRD를 작성한다.
  - 출처: `deanpeters/Product-Manager-Skills`, `skills/prd-development`
- `deliver-user-stories`: PRD나 기능 설명을 사용자 스토리와 Given/When/Then 인수 기준으로 분해한다.
  - 출처: `product-on-purpose/pm-skills`, `skills/deliver-user-stories`
- `roadmap-prioritization`: 기능 후보, backlog, MVP 범위, 로드맵 단계를 명시적 기준으로 우선순위화한다.
- `release-readiness-review`: 기능, 마일스톤, MVP의 출시 준비 상태를 scope, acceptance criteria, QA, 운영, 위험 기준으로 점검한다.
- `stakeholder-status-update`: 계획, 진행 상황, 검증 결과, 위험, 의사결정 사항을 이해관계자용 업데이트로 정리한다.

현재 범용 PM 스킬은 제품 개발 흐름의 주요 산출물인 발견/리서치 정리, PRD, 사용자 스토리, 우선순위/로드맵, 출시 준비 점검, 이해관계자 커뮤니케이션을 포함한다. 더 세부적인 PM 스킬은 반복 산출물이 명확해질 때 추가한다.

### 프로젝트 특화 스킬

- `rvc-product-scope`: RVC Vocal To Voice 제품 범위, Phase 경계, 사용자 흐름, MVP 요구사항을 검토한다.
- `rvc-rights-policy-gates`: 동의, 권리, 모델 상태, 다운로드 정책, 철회, 삭제, 감사 로그 요구사항을 검토한다.
- `rvc-quality-qc`: 학습 데이터 품질, 보컬 분리 품질, 변환 결과 품질, 피드백, QC 인수 기준을 검토한다.

## 추천 사용 흐름

1. 발견 내용과 문제를 정리한다.
   - 예: `@product-discovery-synthesis 사용자 인터뷰 메모를 문제 테마, JTBD, 검증할 가정으로 정리해줘.`
2. 제품 범위를 정리한다.
   - 예: `@rvc-product-scope planning/phase-1-requirements_ko.md를 읽고 Phase 1 범위가 아닌 항목과 누락된 사용자 흐름을 찾아줘.`
3. PRD 구조를 보강한다.
   - 예: `@prd-development planning/phase-1-requirements_ko.md를 기반으로 PRD에 부족한 문제 정의, 성공 지표, 의존성, 리스크를 제안해줘.`
4. 권리와 정책 게이트를 점검한다.
   - 예: `@rvc-rights-policy-gates 동의 철회 후 모델 비활성화와 변환 차단 요구사항을 인수 기준으로 작성해줘.`
5. 품질 기준을 테스트 가능하게 만든다.
   - 예: `@rvc-quality-qc 변환 결과 피드백 항목을 Given/When/Then 기준으로 보강해줘.`
6. 사용자 스토리로 분해한다.
   - 예: `@deliver-user-stories 보이스 모델 학습 시나리오를 개발 가능한 사용자 스토리와 acceptance criteria로 나눠줘.`
7. 로드맵과 MVP 우선순위를 정한다.
   - 예: `@roadmap-prioritization Phase 1 후보 기능을 must/should/later로 나누고 판단 기준을 설명해줘.`
8. 출시 준비 상태를 점검한다.
   - 예: `@release-readiness-review Phase 1 MVP 출시 전 blocker, risk, follow-up을 정리해줘.`
9. 이해관계자 업데이트를 작성한다.
   - 예: `@stakeholder-status-update 현재 실행 계획과 검증 결과를 PM 주간 업데이트로 정리해줘.`

## 문서별 권장 스킬

- `planning/mvp-roadmap_ko.md`: `rvc-product-scope`, `roadmap-prioritization`, `prd-development`
- `planning/phase-1-requirements_ko.md`: `prd-development`, `deliver-user-stories`, `rvc-product-scope`, `release-readiness-review`
- `planning/ia-roadmap_ko.md`: `rvc-product-scope`, `deliver-user-stories`, `roadmap-prioritization`
- `planning/service-domain-research_ko.md`: `product-discovery-synthesis`, `rvc-product-scope`
- `docs/operations/privacy-consent-rights.md`: `rvc-rights-policy-gates`
- `docs/quality/product-quality.md`: `rvc-quality-qc`
- `docs/quality/voice-conversion-quality-evaluation.md`: `rvc-quality-qc`
- `docs/exec-plans/active/`: `stakeholder-status-update`, `release-readiness-review`

## 사용 규칙

- 제품 의도와 요구사항은 `planning/`을 기준으로 확인한다.
- 구현, 운영, 품질, 검증 규칙은 `docs/`를 기준으로 확인한다.
- 동의, 소유권, 모델 상태, 정책, 감사 검사를 우회하는 학습 또는 변환 경로를 문서화하지 않는다.
- 품질 기준은 가능하면 측정 가능하게 쓰되, 실험으로 확인되지 않은 임계값은 TBD로 둔다.
- 큰 문서 변경은 `docs/exec-plans/active/` 실행 계획에서 시작한다.

## 검증

선택 검증으로 스킬 구조를 확인한다. 이 검증은 `${CODEX_HOME:-$HOME/.codex}` 아래의 `skill-creator` 시스템 스킬과 Python `PyYAML` 모듈이 필요하다.

```bash
python3 "${CODEX_HOME:-$HOME/.codex}/skills/.system/skill-creator/scripts/quick_validate.py" .codex/skills/rvc-product-scope
python3 "${CODEX_HOME:-$HOME/.codex}/skills/.system/skill-creator/scripts/quick_validate.py" .codex/skills/rvc-rights-policy-gates
python3 "${CODEX_HOME:-$HOME/.codex}/skills/.system/skill-creator/scripts/quick_validate.py" .codex/skills/rvc-quality-qc
python3 "${CODEX_HOME:-$HOME/.codex}/skills/.system/skill-creator/scripts/quick_validate.py" /Users/abyul/Desktop/project/codex-project-harness/skills/generic-pm/prd-development
python3 "${CODEX_HOME:-$HOME/.codex}/skills/.system/skill-creator/scripts/quick_validate.py" /Users/abyul/Desktop/project/codex-project-harness/skills/generic-pm/deliver-user-stories
python3 "${CODEX_HOME:-$HOME/.codex}/skills/.system/skill-creator/scripts/quick_validate.py" /Users/abyul/Desktop/project/codex-project-harness/skills/generic-pm/product-discovery-synthesis
python3 "${CODEX_HOME:-$HOME/.codex}/skills/.system/skill-creator/scripts/quick_validate.py" /Users/abyul/Desktop/project/codex-project-harness/skills/generic-pm/roadmap-prioritization
python3 "${CODEX_HOME:-$HOME/.codex}/skills/.system/skill-creator/scripts/quick_validate.py" /Users/abyul/Desktop/project/codex-project-harness/skills/generic-pm/release-readiness-review
python3 "${CODEX_HOME:-$HOME/.codex}/skills/.system/skill-creator/scripts/quick_validate.py" /Users/abyul/Desktop/project/codex-project-harness/skills/generic-pm/stakeholder-status-update
```

저장소 전체 검증을 실행한다.

```bash
./scripts/verify.sh
```

`./scripts/verify.sh`는 중앙 하네스 공통 검사 후 프로젝트별 `./scripts/project_verify.sh`를 실행한다.
