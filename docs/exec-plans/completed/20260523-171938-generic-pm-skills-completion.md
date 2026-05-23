# 범용 PM 스킬 보강

## 상태

완료

## 목표

- 현재 PM 관련 스킬 중 범용 PM 업무 흐름에서 빠진 영역을 확인한다.
- PRD와 사용자 스토리 외의 일반 PM 산출물을 만들 수 있도록 필요한 스킬을 추가한다.
- Codex PM 기획 스킬 사용 가이드를 새 스킬 목록과 권장 사용 흐름에 맞춘다.

## 단계

- PM 스킬 커버리지 보강.

## 관련 문서

- `docs/engineering/codex-skills.md`
- `docs/exec-plans/completed/20260523-164427-pm-planner-skills.md`
- `planning/index.md`
- `planning/mvp-roadmap_ko.md`
- `planning/phase-1-requirements_ko.md`

## 영향 파일

- `.codex/skills/**`
- `docs/engineering/codex-skills.md`
- `docs/exec-plans/active/**`
- `docs/exec-plans/completed/**`
- `artifacts/runs/**`

## 아티팩트

- `artifacts/runs/20260523-171938-generic-pm-skills-completion/run.md`

## 인수 기준

- 기존 범용 PM 스킬과 프로젝트 특화 스킬을 구분해 확인한다.
- 범용 PM 업무 흐름에서 빠진 핵심 스킬이 있으면 `.codex/skills/`에 추가한다.
- 추가 스킬은 `SKILL.md`와 `agents/openai.yaml`을 포함한다.
- `docs/engineering/codex-skills.md`가 새 스킬과 권장 사용 흐름을 설명한다.
- `./scripts/verify.sh`가 통과한다.

## 구현 계획

1. 현재 `.codex/skills/`와 PM 스킬 가이드를 확인한다.
2. 범용 PM 커버리지 갭을 정리한다.
3. 필요한 스킬과 agents metadata를 추가한다.
4. 사용 가이드와 검증 기록을 갱신한다.
5. 검증을 실행한다.

## 검증

```bash
./scripts/verify.sh
```

## 구현 담당

- Implementation Agent: Codex

## 테스트 담당

- 해당 없음: 문서와 스킬 파일만 변경한다.

## 테스트 명령

```bash
./scripts/verify.sh
```

## 테스트 검증 결과

- 통과: `./scripts/verify.sh`
- 통과: `quick_validate.py` 개별 실행, 신규 스킬 4개 모두 valid

## 결정 기록

- 기존 범용 스킬은 `prd-development`, `deliver-user-stories`다.
- 확인 결과 범용 PM 업무 흐름 중 discovery synthesis, roadmap prioritization, release readiness, stakeholder communication이 별도 스킬로 없었다.
- 신규 범용 스킬로 `product-discovery-synthesis`, `roadmap-prioritization`, `release-readiness-review`, `stakeholder-status-update`를 추가했다.
- RVC 특화 스킬은 범용 PM 스킬에 섞지 않고 별도로 유지한다.

## 위험

- 스킬을 과도하게 세분화하면 선택 부담이 늘 수 있으므로, 반복 산출물이 명확한 범용 PM 업무에 한정한다.
