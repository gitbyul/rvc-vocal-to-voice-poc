# 독립 테스트와 자동 병합 하네스

코드 개발 작업은 구현 에이전트의 자기 확신에 의존하지 않는다. 구현 에이전트와 다른 테스트 에이전트가 테스트를 작성하거나 검증하고, 그 증거가 실행 계획과 작업 아티팩트에 남아 있을 때만 `main` 병합을 허용한다.

## 원칙

- 구현 에이전트는 기능 구현과 최소 자기 검증을 수행한다.
- 테스트 에이전트는 구현 의도를 검토하고 독립적으로 테스트 케이스를 작성하거나 보강한다.
- 구현 에이전트와 테스트 에이전트는 같은 이름이면 안 된다.
- 테스트 명령과 결과는 실행 계획에 기록한다.
- 테스트가 통과하지 않은 브랜치는 `main`으로 병합하지 않는다.
- 병합 전후 모두 기본 하네스 검증을 실행한다.

## 실행 계획 필드

코드 변경을 포함하는 실행 계획은 다음 섹션을 추가한다.

```md
## 구현 담당

- Implementation Agent: <이름 또는 식별자>

## 테스트 담당

- Test Agent: <이름 또는 식별자>

## 테스트 명령

```bash
<테스트 명령>
```

## 테스트 검증 결과

- 통과: <날짜와 근거>
```

문서 전용 변경은 독립 테스트 담당이 필요하지 않을 수 있다. 단, 코드 변경이나 런타임 동작 변경은 독립 테스트 담당을 요구한다.

## 병합 흐름

1. 작업 브랜치 또는 worktree에서 구현한다.
2. 구현 에이전트가 커밋한다.
3. 테스트 에이전트가 테스트를 작성하거나 보강한다.
4. 테스트 에이전트가 테스트 명령과 결과를 실행 계획에 기록한다.
5. `./scripts/finish_task.sh`로 실행 계획을 completed로 이동한다.
6. `./scripts/harness_merge.sh <작업-브랜치>`를 실행한다.
7. 병합 스크립트가 독립 테스트 증거, 기본 검증, clean worktree를 확인한다.
8. `main` 병합 후 다시 기본 검증을 실행한다.

Codex worktree 작업은 다음 단축 흐름을 사용할 수 있다.

```bash
./scripts/start_codex_worktree.sh "작업 이름" chore/work-slug
cd ../rvc-vocal-to-voice-poc-chore-work-slug
# 구현, 테스트 담당 기록, 검증 결과 기록
./scripts/finish_codex_worktree_task.sh "chore(harness): 한국어 커밋 설명"
```

단축 흐름도 독립 테스트 증거와 completed 실행 계획 요구사항을 우회하지 않는다. `main` worktree가 깨끗하지 않거나 fast-forward 병합이 불가능하면 자동 병합은 실패한다.

## 도구

독립 테스트 증거 확인:

```bash
python3 scripts/check_test_handoff.py --base main --branch <작업-브랜치>
```

검증 후 병합:

```bash
./scripts/harness_merge.sh <작업-브랜치>
```
