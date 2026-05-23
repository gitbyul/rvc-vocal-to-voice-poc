# 공통 하네스와 범용 PM 스킬 중앙 분리

## 상태

완료

## 목표

- 범용 하네스 엔지니어링과 범용 PM 스킬을 `/Users/abyul/Desktop/project/codex-project-harness` 중앙 디렉터리로 분리한다.
- 중앙 디렉터리에 사용법을 설명하는 `README.md`를 작성한다.
- 중앙 디렉터리는 직접 해당 디렉터리에서 에이전트를 실행해 수정하는 경우 외에는 수정하지 않도록 규칙을 정의한다.
- 현재 RVC 프로젝트는 중앙 하네스를 참조하는 설정과 프로젝트별 검증 확장점을 갖는다.

## 단계

- 공통 하네스 중앙화.

## 관련 문서

- `AGENTS.md`
- `README.md`
- `docs/engineering/commit-automation.md`
- `docs/engineering/codex-skills.md`
- `docs/exec-plans/README.md`

## 영향 파일

- `.codex-harness.yml`
- `scripts/verify.sh`
- `scripts/project_verify.sh`
- `docs/exec-plans/active/**`
- `docs/exec-plans/completed/**`
- `artifacts/runs/**`
- `../codex-project-harness/**`

## 아티팩트

- `artifacts/runs/20260523-173523-shared-harness-extraction/run.md`

## 인수 기준

- `/Users/abyul/Desktop/project/codex-project-harness/README.md`가 사용법, 업데이트 흐름, 수정 보호 규칙을 설명한다.
- 중앙 하네스에 범용 PM 스킬, 공통 scripts, githooks, GitHub workflow, installer가 배치된다.
- 중앙 하네스는 프로젝트별 검증을 `scripts/project_verify.sh`로 위임하는 구조를 설명한다.
- 현재 프로젝트에는 `.codex-harness.yml`이 추가된다.
- 현재 프로젝트의 `./scripts/verify.sh`가 계속 통과한다.
- 중앙 하네스의 `./installer/validate.sh`가 통과한다.

## 구현 계획

1. 중앙 디렉터리 구조를 만든다.
2. 범용 하네스와 범용 PM 스킬을 중앙 디렉터리로 복사한다.
3. 중앙 README, AGENTS, installer, manifest를 작성한다.
4. 현재 프로젝트에 `.codex-harness.yml`과 프로젝트별 검증 확장점을 추가한다.
5. 중앙/프로젝트 검증을 실행한다.

## 검증

```bash
/Users/abyul/Desktop/project/codex-project-harness/installer/validate.sh
./scripts/verify.sh
```

## 구현 담당

- Implementation Agent: Codex

## 테스트 담당

- Test Agent: Codex CLI verification

## 테스트 명령

```bash
/Users/abyul/Desktop/project/codex-project-harness/installer/validate.sh
./scripts/verify.sh
```

## 테스트 검증 결과

- 통과: `/Users/abyul/Desktop/project/codex-project-harness/installer/validate.sh`
- 통과: `/Users/abyul/Desktop/project/codex-project-harness/installer/update.sh /Users/abyul/Desktop/project/rvc-vocal-to-voice-poc`
- 통과: `./scripts/verify.sh`

## 결정 기록

- 중앙 하네스는 프로젝트 로컬 파일을 업데이트하는 원본으로 사용한다.
- 프로젝트별 검증은 중앙 `verify.sh`에 직접 넣지 않고 각 프로젝트의 `scripts/project_verify.sh`에 둔다.
- 중앙 `installer/update.sh`는 `rsync --delete`를 쓰지 않아 프로젝트별 검증 스크립트를 삭제하지 않는다.
- 중앙 디렉터리는 다른 프로젝트 작업 중 수정하지 않는 보호 규칙을 둔다.

## 위험

- 중앙 하네스와 프로젝트 로컬 복사본이 drift될 수 있으므로 `.codex-harness.yml`과 update 스크립트로 갱신 경로를 명시한다.
