# Vocal To Voice 시스템 상세 설명 문서

## 1. 문서 목적

이 문서는 RVC 기반 Vocal To Voice 시스템을 제품 기획자, 의사결정자, 개발 리드가 한눈에 이해하기 위한 상세 설명 문서다. 구현 작업 문서가 "무엇을 개발할 것인가"를 Goal 단위로 정의한다면, 이 문서는 "왜 이런 구조가 필요한가", "각 구성요소가 어떤 역할을 하는가", "어떤 순서로 개발해야 하는가", "어디를 주의해야 하는가"를 설명한다.

## 2. 고객 니즈

고객이 원하는 핵심 기능은 다음이다.

> 특정 사람의 목소리를 학습한 뒤, 기존 노래 또는 가이드 보컬을 그 사람의 목소리로 부른 것처럼 변환하는 기능

사용자는 텍스트를 입력하는 것이 아니라, 이미 존재하는 보컬 오디오를 입력한다. 시스템은 원본 보컬의 멜로디, 박자, 발음, 가사 흐름을 유지하면서 목표 목소리의 음색으로 변환해야 한다.

예시:

```text
목표 목소리 데이터: A라는 사람의 노래/말소리 샘플
원본 보컬: B가 부른 가이드 보컬
결과물: A가 같은 노래를 부른 것처럼 들리는 변환 보컬
```

## 3. 시스템 한 줄 정의

Vocal To Voice 시스템은 **목표 목소리 학습 + 원본 보컬 분리 + RVC 보컬 변환 + 결과 믹스/다운로드**를 자동화하는 백엔드 파이프라인이다.

전체 흐름:

```text
목표 목소리 데이터 업로드
-> RVC 보이스 모델 학습
-> 원본 노래 또는 가이드 보컬 업로드
-> 보컬 분리
-> 목표 보이스로 보컬 변환
-> 반주와 합친 preview mix 생성
-> stem 및 결과물 다운로드
```

## 4. 핵심 구성요소

### 4.1 Voice Model Training Engine

목표 사람의 목소리를 학습하는 엔진이다.

입력:

- 목표 목소리의 음성 또는 가창 데이터
- 사용 동의 및 권리 정보
- 학습 옵션

처리:

- 오디오 검증
- 무음 제거 및 세그먼트 분할
- 피치 추출
- HuBERT feature 추출
- RVC 모델 학습
- retrieval index 생성

출력:

```text
voice_model.pth
voice_model.index
model_manifest.json
training_report.json
```

이 엔진이 중요한 이유:

- 목표 목소리의 음색 품질을 결정한다.
- 학습 데이터 품질이 낮으면 이후 변환 품질도 낮아진다.
- 권리 동의와 모델 소유권이 여기서 시작된다.

주의할 점:

- 한 모델에는 한 명의 목소리만 넣는 것이 원칙이다.
- 학습 데이터에 반주, 코러스, 리버브, 관객 소리, 다른 사람 목소리가 섞이면 품질이 크게 떨어진다.
- RVC 학습은 GPU가 사실상 필요하다.
- 모델 weight와 index는 민감 자산으로 취급해야 한다.

## 5. Vocal Preparation Engine

원본 노래에서 변환할 보컬을 준비하는 엔진이다. 사용자가 완성곡을 올릴 수도 있고, 이미 분리된 보컬 stem을 올릴 수도 있다.

입력:

- 완성곡
- 보컬 stem
- 가이드 보컬

처리:

- 파일 검증
- 표준 WAV 변환
- UVR 기반 1차 보컬/반주 분리
- Demucs 기반 반주 stem 분리
- 보컬 누수 검사
- phase inversion 기반 보정 후보 생성
- RVC 입력에 적합한 main vocal 확정

출력:

```text
main_vocal.wav
instrumental_final.wav
drums.wav
bass.wav
other.wav
separation_report.json
```

이 엔진이 중요한 이유:

- RVC 변환 품질은 입력 보컬 stem 품질에 매우 크게 좌우된다.
- 보컬에 반주가 남아 있으면 변환 결과에도 반주 잔상이 생긴다.
- 보컬이 너무 손상되면 변환 후 기계음, 음정 흔들림, 발음 붕괴가 발생한다.

주의할 점:

- UVR와 Demucs 결과를 무조건 섞으면 안 된다.
- phase inversion은 sample alignment가 맞을 때만 유효하다.
- 모든 중간 파일은 WAV 기반으로 유지해야 한다.
- MP3는 중간 처리용으로 쓰면 안 되고, 최종 미리듣기용으로만 제한하는 것이 좋다.

## 6. Voice Conversion Engine

준비된 원본 보컬을 목표 보이스 모델로 변환하는 엔진이다.

입력:

- main_vocal.wav
- target voice model pth
- target voice index
- 변환 옵션

주요 옵션:

- `transpose`: 키 변경
- `f0_method`: 피치 추출 방식
- `index_rate`: 목표 목소리 특성 반영 강도
- `protect`: 무성음, 숨소리, 치찰음 보호 정도
- `filter_radius`: 피치 튐 완화
- `rms_mix_rate`: 음량 envelope 보존 방식

출력:

```text
converted_vocal.wav
conversion_report.json
```

이 엔진이 중요한 이유:

- 실제로 사용자가 듣는 "목소리 변환" 결과가 여기서 만들어진다.
- 같은 모델이라도 옵션에 따라 결과 품질이 크게 달라진다.
- 남성 목소리와 여성 목소리 사이의 변환은 키 조정이 중요하다.

주의할 점:

- `index_rate`를 높이면 목표 음색은 강해지지만 노이즈도 강해질 수 있다.
- `protect` 설정이 부적절하면 발음이나 숨소리가 깨질 수 있다.
- 피치 추출이 실패하면 노래 음정이 불안정해진다.
- 입력 보컬이 chorus나 duet이면 단일 목소리 변환 결과가 불안정할 수 있다.

## 7. Mix & Export Engine

변환된 보컬과 반주를 합쳐 사용자가 확인하고 다운로드할 수 있는 결과물을 만드는 엔진이다.

입력:

- converted_vocal.wav
- instrumental_final.wav
- drums/bass/other stems

출력:

- 변환 보컬 stem
- 반주 stem
- preview mix
- 개별 stem
- 품질 리포트

예시:

```text
converted_vocal.wav
instrumental_final.wav
preview_mix.wav
drums.wav
bass.wav
other.wav
```

주의할 점:

- preview mix는 최종 마스터 음원이 아니다.
- 보컬과 반주를 합치면서 clipping이 생기지 않도록 해야 한다.
- 결과물 다운로드 권한을 확인해야 한다.
- 어떤 모델과 어떤 입력으로 만들어진 결과인지 추적 가능해야 한다.

## 8. 백엔드 구조

이 시스템은 처리 시간이 긴 GPU 작업이 많다. 따라서 웹 서버가 직접 모델을 실행하면 안 된다.

권장 구조:

```text
FastAPI
  요청 검증, 권한 확인, Job 생성, 상태 조회, 다운로드 권한 확인

Celery
  긴 작업을 비동기로 실행

Redis
  Celery broker/result backend

PostgreSQL
  Job, Artifact, Model, Consent, Audit 상태 저장

Object Storage 또는 Local Storage
  업로드 파일, 모델 파일, 변환 결과 저장

GPU Worker
  UVR, Demucs, RVC 학습, RVC 변환 실행
```

API는 즉시 응답해야 한다.

```text
사용자 요청
-> Job 생성
-> 202 Accepted 반환
-> 백그라운드 worker에서 처리
-> 사용자는 상태를 조회
-> 완료 후 결과 다운로드
```

## 9. Job 구조

주요 Job 유형:

- `voice_training`
- `source_separation`
- `voice_conversion`
- `mix_export`

공통 상태:

```text
queued
validating
preprocessing
training
indexing
separating
converting
mixing
succeeded
failed
cancel_requested
cancelled
timed_out
retrying
```

Job이 필요한 이유:

- GPU 작업은 오래 걸린다.
- 실패와 재시도가 필요하다.
- 사용자가 진행 상태를 봐야 한다.
- 어떤 입력이 어떤 결과로 이어졌는지 추적해야 한다.

## 10. 파일과 산출물 관리

모든 파일은 Artifact로 관리한다.

Artifact 예시:

- 학습 원본 데이터
- 전처리된 학습 세그먼트
- RVC 모델 weight
- RVC index
- 원본 노래
- 분리된 보컬
- 분리된 반주
- 변환된 보컬
- preview mix
- 품질 리포트

중요 원칙:

- 로컬 파일 경로를 사용자에게 노출하지 않는다.
- 다운로드는 권한 확인 후 제공한다.
- 모든 파일은 checksum을 가진다.
- 어떤 Job에서 생성되었는지 기록한다.
- 삭제/철회 요청에 대응할 수 있어야 한다.

## 11. 권리와 동의

이 시스템에서 권리와 동의는 핵심 기능이다.

반드시 분리해야 하는 동의:

1. 목표 목소리 데이터 업로드 동의
2. 목표 목소리 모델 학습 동의
3. 해당 모델로 보컬 변환을 수행하는 동의
4. 변환 결과를 다운로드하거나 외부에서 사용하는 동의
5. 원본 노래 또는 보컬 입력에 대한 사용 권리 확인

주의할 점:

- 사용자가 목소리 파일을 업로드했다고 해서 모델 학습 권리가 자동으로 생기지 않는다.
- 모델 학습 동의가 있다고 해서 상업적 사용 권리가 자동으로 생기지 않는다.
- 원본 노래 업로드 권리와 목표 목소리 사용 권리는 별개의 문제다.
- 동의 철회 시 학습 데이터, 모델, index, 생성 결과를 어떻게 처리할지 정책이 필요하다.

## 12. GPU와 운영

RVC 학습, Demucs, UVR, RVC 변환은 GPU 사용량이 크다.

권장 운영 방식:

- GPU worker는 GPU 1장당 동시 작업 1개부터 시작한다.
- worker는 일정 작업 수 후 재시작한다.
- 각 작업 후 VRAM 정리 로직을 실행한다.
- 작업 실패 시 partial 파일을 정리한다.
- OOM 발생 시 batch size, segment size를 줄여 재시도한다.

VRAM 정리 기본 흐름:

```python
try:
    run_model_job()
finally:
    del model
    del tensors
    gc.collect()
    torch.cuda.empty_cache()
    torch.cuda.ipc_collect()
```

주의할 점:

- `torch.cuda.empty_cache()`만으로 모든 메모리가 해제되는 것은 아니다.
- 살아 있는 tensor 참조를 먼저 제거해야 한다.
- OOM 이후 같은 프로세스를 계속 쓰면 불안정할 수 있다.
- 안정화 전에는 `worker_max_tasks_per_child=1`로 시작하는 것이 안전하다.

## 13. 품질 평가

품질은 단순히 "목소리가 비슷한가"만 보면 안 된다.

평가 항목:

- 목표 보이스 유사도
- 원본 멜로디 보존
- 음정 안정성
- 발음/가사 보존
- 자연스러움
- 기계음/깨짐/metallic artifact
- 보컬 분리 품질
- 반주 누수
- preview mix에서의 조화

자동 평가:

- waveform peak/clipping
- f0 correlation
- f0 RMSE
- residual RMS
- duration alignment
- ASR 기반 가사 보존 점수

사람 평가:

- 1~5점 자연스러움
- 1~5점 목소리 유사도
- 문제 구간 표시
- 원본 대비 선호도

Phase 1에서는 자동 평가만으로 충분하지 않다. 반드시 내부 청취 평가가 필요하다.

## 14. 주요 실패 케이스

### 학습 데이터 문제

- 데이터가 너무 짧다.
- 여러 사람 목소리가 섞여 있다.
- 반주나 리버브가 강하다.
- 클리핑이 있다.
- 음역이 변환 대상 곡과 너무 다르다.

결과:

- 목표 목소리 유사도가 낮다.
- 소리가 깨진다.
- 고음에서 찢어진다.
- 원본 보컬 음색이 남는다.

### 보컬 분리 문제

- 반주가 보컬 stem에 남는다.
- 보컬이 instrumental에 남는다.
- 코러스나 더블링이 섞인다.
- phase alignment가 깨진다.

결과:

- 변환 결과에 배경음 잔상이 생긴다.
- preview mix가 탁해진다.
- RVC가 악기 소리까지 변환하려고 한다.

### 변환 옵션 문제

- transpose가 맞지 않는다.
- f0 method가 곡에 맞지 않는다.
- index_rate가 너무 높거나 낮다.
- protect 설정이 부적절하다.

결과:

- 음정이 불안정하다.
- 발음이 깨진다.
- 목표 음색이 약하다.
- 기계음이 강하다.

## 15. 개발 우선순위

### 1단계: Job/Artifact 기반 뼈대

모델을 바로 붙이지 말고 mock runtime으로 먼저 API와 Job 흐름을 만든다.

목표:

- 업로드
- Job 생성
- 상태 조회
- artifact 저장
- 다운로드 권한 확인
- 실패/재시도 상태 처리

### 2단계: Vocal Preparation Engine

UVR+Demucs Pipeline C를 붙인다.

목표:

- 원본 노래 업로드
- 보컬/반주 분리
- Demucs stem 분리
- QC report 생성

### 3단계: RVC Training Engine

RVC 모델 학습을 붙인다.

목표:

- 학습 데이터 검증
- RVC 학습
- index 생성
- 모델 등록

### 4단계: RVC Conversion Engine

목표 보이스로 보컬 변환을 수행한다.

목표:

- 모델 선택
- vocal stem 선택
- 변환 옵션 적용
- converted vocal 생성

### 5단계: Mix & Export

결과물을 사용자가 확인하고 받을 수 있게 한다.

목표:

- preview mix 생성
- stem 다운로드
- 품질 피드백 수집

### 6단계: 권리/감사/운영 강화

제품화에 필요한 통제 계층을 강화한다.

목표:

- 동의/권리 확인
- audit event
- 모델 비활성화
- 삭제/철회 요청
- 운영 콘솔

## 16. Phase 1 성공 기준

Phase 1은 다음을 만족하면 성공으로 본다.

- 권리 확보된 목표 목소리 데이터로 RVC 모델을 만들 수 있다.
- 원본 노래 또는 가이드 보컬에서 변환 가능한 보컬 stem을 만들 수 있다.
- 목표 보이스 모델로 보컬을 변환할 수 있다.
- 변환 결과가 원본 멜로디와 리듬을 유지한다.
- 변환 결과가 목표 목소리 음색을 일정 수준 이상 반영한다.
- 결과물을 미리듣기하고 다운로드할 수 있다.
- 학습 데이터, 모델, 원본 오디오, 변환 결과, 동의 기록이 모두 추적 가능하다.
- 실패 원인과 품질 문제가 리포트로 남는다.

## 17. 가장 중요한 의사결정

현재 시점의 핵심 결정은 다음이다.

1. RVC를 기준 변환 기술로 둔다.
2. UVR+Demucs는 RVC 입력 보컬을 만들기 위한 전처리 엔진으로 둔다.
3. FastAPI는 긴 작업을 직접 실행하지 않는다.
4. GPU 작업은 Celery worker로 분리한다.
5. 모든 파일은 Artifact로 관리한다.
6. 모든 학습/변환/다운로드는 동의와 권리 정책을 통과해야 한다.
7. Phase 1은 실시간 변환을 목표로 하지 않는다.
8. 품질 평가는 자동 지표와 사람 청취 평가를 함께 사용한다.

## 18. 다음에 결정해야 할 사항

- Phase 1에서 사용할 기본 RVC 구현체와 commit/version
- UVR 모델 기본값
- Demucs 모델 기본값
- 최소 GPU 사양
- 최소 학습 데이터 길이
- 학습 데이터에 말소리만 허용할지, 가창 데이터도 허용할지
- 완성곡 업로드 시 보컬 분리를 필수로 할지 선택으로 둘지
- 결과물 다운로드를 POC에서 허용할지
- 외부 공개/상업 이용을 Phase 1에서 완전히 차단할지
- 동의 철회 시 기존 변환 결과까지 삭제할지

## 19. 결론

Vocal To Voice 시스템은 단일 모델 호출로 끝나는 제품이 아니다. 목표 목소리 학습, 원본 보컬 준비, 보컬 변환, 믹스/다운로드, 권리 추적, GPU 운영이 모두 연결된 파이프라인 제품이다.

가장 먼저 만들어야 하는 것은 화려한 UI가 아니라 안정적인 백엔드 흐름이다.

```text
Upload
-> Job
-> Artifact
-> Model Runtime
-> Result
-> Audit
```

이 구조가 먼저 안정화되어야 UVR, Demucs, RVC 모델을 안전하게 교체하거나 개선할 수 있다.
