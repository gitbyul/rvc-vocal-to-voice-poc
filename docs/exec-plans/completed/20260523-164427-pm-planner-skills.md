# PM 기획 스킬 도입과 RVC 특화 스킬 구성

## 상태

완료

## 목표

- PM/기획자가 제품 문서를 보완할 때 사용할 수 있는 외부 PM 스킬을 프로젝트 스코프로 도입한다.
- RVC 보컬 변환, 권리/동의, 품질 기준에 특화된 프로젝트 전용 스킬을 추가한다.
- Codex CLI/Codex App에서 스킬을 어떻게 호출하고 어떤 문서를 보완해야 하는지 사용 가이드를 문서화한다.

## 단계

- PM 문서 보완 스킬 구성.

## 관련 문서

- `AGENTS.md`
- `docs/index.md`
- `planning/index.md`
- `planning/mvp-roadmap_ko.md`
- `planning/phase-1-requirements_ko.md`
- `docs/operations/privacy-consent-rights.md`
- `docs/quality/product-quality.md`
- `docs/quality/voice-conversion-quality-evaluation.md`

## 영향 파일

- `.codex/skills/**`
- `docs/engineering/codex-skills.md`
- `docs/index.md`
- `docs/exec-plans/active/**`
- `artifacts/runs/**`

## 아티팩트

- `artifacts/runs/20260523-164423-pm-planner-skills/run.md`

## 인수 기준

- 외부 PM 스킬 2종이 프로젝트 저장소 안에서 참조 가능한 형태로 추가된다.
- RVC/권리/품질 특화 스킬이 각각 `SKILL.md`와 필요한 참조 문서를 포함한다.
- 사용 가이드가 Codex CLI/Codex App에서의 호출 예시와 문서 보완 흐름을 설명한다.
- `./scripts/verify.sh`가 통과하거나 실행 불가 항목을 기록한다.

## 구현 계획

1. 외부 PM 스킬 저장소 구조를 확인하고 필요한 스킬만 프로젝트에 배치한다.
2. 프로젝트 전용 스킬 3개를 작성한다.
3. 사용 가이드를 추가하고 문서 지도에 연결한다.
4. Gemini CLI와 멀티에이전트 검토 결과를 반영한다.
5. 검증 명령을 실행하고 결과를 기록한다.

## 검증

```bash
./scripts/verify.sh
```

## 구현 담당

- Implementation Agent: Codex
- 보조 검토: Gemini CLI
- 보조 검토: Multi-agent explorer

## 테스트 담당

- 해당 없음: 문서와 스킬 파일만 변경한다.

## 테스트 명령

```bash
./scripts/verify.sh
```

## 테스트 검증 결과

- 통과: 스킬 frontmatter 수동 검사
- 통과: `agents/openai.yaml` 구조 수동 검사
- 통과: `./scripts/verify.sh`
- 참고: `quick_validate.py`와 `generate_openai_yaml.py`는 로컬 Python 환경에 `yaml` 모듈이 없어 실행하지 못했다.

## 결정 기록

- 외부 PM 스킬은 전역 설치가 아니라 프로젝트 저장소의 `.codex/skills/` 안에 배치해 팀 단위로 버전 관리한다.
- RVC 특화 지식은 범용 PM 스킬에 섞지 않고 별도 스킬로 분리한다.
- Gemini CLI 검토 결과, PRD, 사용자 스토리, RVC 도메인, 권리/동의, 품질 기준, 비동기 작업 UX, 보안/데이터 정책, 문서 협업이 PM 보완 축으로 적합하다고 판단했다.
- 멀티에이전트 검토 결과, 프로젝트 특화 스킬은 제품 범위, 권리 정책 게이트, 품질 QC를 우선 구성하고 모델 파이프라인, 추적성, 하네스 스킬은 후속 후보로 남긴다.
- 재개 검토에서 외부 PRD 스킬의 끊어진 upstream 의존 참조를 제거하고, `agents/openai.yaml` 형식을 `interface` 구조와 `$skill-name` 기본 프롬프트로 통일했다.
- 재개 검토에서 Phase 1의 full song, vocal stem, guide vocal 입력 범위, 업로드 전 동의/권리 게이트, separated stem, preview mix, input hash, preprocessing/indexing/operator QC 기준을 명시했다.

## 위험

- 외부 스킬은 upstream 변경을 자동 추적하지 않는다. 갱신 시 출처와 버전을 수동으로 확인해야 한다.
- 프로젝트 루트 `.codex/skills/` 자동 인식 여부는 Codex 실행 환경에 따라 다를 수 있다. 자동 인식되지 않으면 사용 가이드의 전역 동기화 명령을 사용한다.
