# RVC Vocal To Voice 서비스 도메인 조사

## 1. 목적

이 문서는 RVC 기반 Vocal To Voice POC를 구축하기 전에 제품, 기술, 운영, 권리 정책 관점에서 알아야 할 서비스 도메인을 정리한다.

Phase 1의 목표는 단순히 RVC 모델을 실행하는 것이 아니라, 권리가 확보된 보이스 데이터로 목표 보이스 모델을 학습하고 원본 노래 또는 가이드 보컬을 해당 보이스가 부른 것처럼 변환하는 흐름을 end-to-end로 검증하는 것이다.

## 2. 서비스 도메인 정의

RVC Vocal To Voice는 다음 도메인이 겹치는 제품이다.

- Singing Voice Conversion: 원본 가창의 멜로디, 리듬, 발음, 가사 흐름을 유지하면서 다른 보컬 음색으로 변환한다.
- Voice Cloning / Digital Voice Replica: 특정 사람의 목소리 특성을 학습하거나 재현한다.
- Music Production Tooling: 보컬 stem, preview mix, DAW 워크플로, A/B 청취, 품질 피드백을 다룬다.
- Rights-Controlled AI Audio Platform: 동의, 권리, 모델 사용 범위, 감사 로그, 철회와 비활성화를 통제한다.
- Async ML Job Platform: 업로드, 전처리, 학습, index 생성, 추론, 결과 저장을 비동기 작업으로 관리한다.

이 제품의 본질은 "RVC 모델을 돌리는 웹앱"이 아니라 권리 통제형 보컬 변환 워크플로다.

## 3. RVC 보컬 변환의 핵심 기술 개념

RVC 기반 보컬 변환은 일반적으로 다음 흐름을 가진다.

1. 목표 보이스 데이터 업로드
2. 오디오 검증: 길이, 무음, 클리핑, 노이즈, 샘플레이트, 채널
3. 전처리: mono 변환, 샘플레이트 표준화, segment 분할, silence trim
4. feature 추출: content feature, F0/pitch feature
5. RVC 모델 학습
6. retrieval index 생성
7. 원본 보컬 업로드 또는 완성곡에서 보컬 분리
8. RVC inference
9. 후처리와 preview mix 생성
10. 품질 평가와 감사 기록

RVC의 중요한 특징은 입력 보컬의 feature를 목표 보이스 학습 데이터의 유사 feature와 retrieval index로 연결해 음색 반영을 강화한다는 점이다. RVC WebUI 계열 구현도 학습, 추론, feature extraction, F0 extraction, index를 핵심 구성으로 둔다.

보컬 변환에서는 F0 추출 품질이 결과 품질에 직접 영향을 준다. 특히 완성곡 또는 반주가 섞인 입력에서는 pitch estimation이 어려워질 수 있으므로, RMVPE처럼 polyphonic music 환경의 vocal pitch estimation을 목표로 한 방법을 우선 후보로 검토할 수 있다.

## 4. 대상 사용자

### 테스트 사용자

권리가 확보된 목소리 샘플과 원본 보컬을 제공하고 변환 결과를 평가한다.

주요 니즈:

- 학습용 보이스 데이터 업로드
- 원본 노래 또는 가이드 보컬 업로드
- 변환 결과 미리듣기
- 결과 다운로드
- 품질 피드백 제출

### 음악 제작자

데모 보컬, 커버, 가이드 보컬 변환 결과를 제작 워크플로에 활용한다.

주요 니즈:

- 보이스 모델 선택
- 키와 피치 옵션 설정
- 변환 강도 조절
- 보컬 stem 다운로드
- 원본과 변환 결과 비교 청취
- DAW에서 사용할 수 있는 품질의 stem 확보

### 내부 운영자

사용자, 보이스 모델, 학습 작업, 변환 작업, 오남용 리스크를 관리한다.

주요 니즈:

- 학습 데이터 품질 확인
- 작업 상태 확인
- 실패 원인 분석
- 모델 비활성화
- 권리 동의와 감사 로그 확인
- 신고 또는 철회 요청 처리

## 5. 주요 워크플로

### 보이스 모델 학습

1. 사용자를 식별한다.
2. 보이스 학습과 변환 사용 동의를 확인한다.
3. 목표 보이스 데이터셋을 업로드한다.
4. 파일 형식, 총 길이, 무음 비율, 음량, 클리핑, 노이즈를 검증한다.
5. 오디오를 전처리하고 학습 segment로 분할한다.
6. 피치와 음성 feature를 추출한다.
7. RVC 모델 학습 작업을 실행한다.
8. 모델 checkpoint와 retrieval index를 생성한다.
9. 모델 상태를 active 또는 failed로 기록한다.

### 원본 보컬 준비

1. 원본 노래, 보컬 stem, 가이드 보컬 중 입력 유형을 선택한다.
2. 오디오 파일을 업로드한다.
3. 길이, 샘플레이트, 채널, 음량을 검증한다.
4. 완성곡이면 선택적으로 보컬 분리를 수행한다.
5. 분리된 vocal stem과 instrumental stem을 별도 아티팩트로 저장한다.
6. 사용자가 변환 전 보컬 입력을 미리듣기한다.

### RVC 보컬 변환

1. 목표 보이스 모델을 선택한다.
2. 변환할 보컬 입력을 선택한다.
3. transpose, F0 method, index rate, protect 등 기본 옵션을 설정한다.
4. 변환 작업을 생성한다.
5. 비동기 worker가 RVC inference를 수행한다.
6. 변환 보컬 stem을 저장한다.
7. 필요하면 원본 반주와 합친 preview mix를 생성한다.
8. 결과 미리듣기와 다운로드 정책을 적용한다.

### 품질 평가

1. 사용자가 변환 결과를 듣는다.
2. 목표 보이스 유사도, 음정 안정성, 발음 보존, 자연스러움, 노이즈와 깨짐을 평가한다.
3. 문제 구간과 코멘트를 남긴다.
4. 피드백을 모델, 입력 오디오, 변환 작업, 출력 아티팩트와 연결한다.

## 6. 핵심 도메인 객체

- User: 테스트 사용자, 음악 제작자, 운영자 식별
- ConsentRecord: 동의 버전, 사용 범위, 동의 시각, 철회 상태
- VoiceDataset: 학습용 원본 파일 묶음, 총 길이, 검증 상태
- ProcessedVoiceSegment: 전처리된 학습 segment
- TrainingJob: queued, preprocessing, feature_extracting, training, indexing, completed, failed, canceled 상태
- VoiceModel: checkpoint, retrieval index, 모델 버전, 소유자, 상태
- InputAudio: 원본 곡, 보컬 stem, 가이드 보컬
- SeparatedStem: vocal stem, instrumental stem
- ConversionJob: 변환 옵션, 상태, 실패 원인
- GeneratedAudio: converted vocal stem, preview mix
- QualityFeedback: 유사도, 음정, 발음, 자연스러움, 노이즈, 문제 구간
- AuditEvent: 행위자, 행위, 대상, 시각, 주요 메타데이터

초기 데이터 모델은 모델 파일 자체보다 추적성을 우선해야 한다. 변환 결과는 최소한 사용자, 모델, 모델 버전, 입력 오디오 해시, 동의 근거, 생성 시각, 변환 옵션과 연결되어야 한다.

## 7. 권리, 동의, 정책

이 도메인에서는 권리 통제가 제품의 핵심 기능이다. 기술적으로 변환이 가능하더라도 동의와 사용 권리가 확인되지 않으면 학습과 변환을 진행할 수 없어야 한다.

Phase 1에서도 다음 규칙은 우회할 수 없어야 한다.

- 명시적 동의 전에는 학습과 변환을 금지한다.
- 업로드한 목소리와 원본 노래 또는 보컬 입력의 사용 권리를 사용자에게 확인받는다.
- 동의 기록은 동의 버전, 사용 범위, 행위자, 시각을 포함한다.
- 비활성화, 삭제, 철회된 모델은 변환에 사용할 수 없다.
- 다운로드는 파일 존재 여부가 아니라 정책으로 통제한다.
- 운영자 override가 생기더라도 감사 로그에 남긴다.
- 변환 결과는 모델, 입력 오디오, 변환 옵션, 동의 근거와 연결한다.

음성 복제와 보컬 모방은 음악 플랫폼, 저작권, 퍼블리시티권, 개인정보, 생체정보, 사칭 방지 정책과 연결된다. 따라서 POC 단계부터 "나중에 붙일 정책"이 아니라 "모든 경로 앞단의 gate"로 설계해야 한다.

## 8. 품질 평가 기준

보컬 변환 품질은 하나의 점수로 판단하기 어렵다. Phase 1은 청취 기반 평가와 문제 구간 기록을 우선하고, 자동 지표는 보조 신호로 둔다.

핵심 평가 축:

- Target voice similarity: 목표 보이스 음색과 닮았는가
- Pitch stability: 음정이 흔들리거나 깨지지 않는가
- Rhythm preservation: 원본 박자와 타이밍을 유지하는가
- Pronunciation preservation: 가사와 발음이 뭉개지지 않는가
- Artifact level: 금속성, 버징, 노이즈, breath 깨짐, formant 이상이 있는가
- Naturalness: 실제 사람이 부른 것처럼 들리는가
- Mix usability: stem으로 DAW에 넣었을 때 사용할 수 있는가

문제 구간은 timestamp와 코멘트로 남겨야 다음 변환 옵션, 학습 데이터 보강, 보컬 분리 개선의 근거가 된다.

## 9. 주요 리스크

- 학습 데이터가 적거나 품질이 낮으면 목표 보이스 유사도가 불안정하다.
- 완성곡에서 분리한 vocal stem 품질이 낮으면 RVC 결과도 같이 악화된다.
- F0 method 선택이 음정 안정성과 자연스러움에 큰 영향을 준다.
- index 생성 실패 또는 index rate 설정이 음색 반영에 영향을 준다.
- 사용자가 유명 가수나 타인의 목소리를 무단 업로드할 수 있다.
- 생성 결과가 외부 배포되면 플랫폼 정책, 저작권, 퍼블리시티권 이슈가 발생할 수 있다.
- GPU 작업 실패, 긴 처리 시간, retry, timeout, artifact cleanup 같은 운영 문제가 빠르게 드러난다.
- 모델 파일, 입력 오디오, 출력 오디오가 민감 자산으로 누적되므로 접근 제어와 보존 정책이 필요하다.

## 10. Phase 1 검증 우선순위

Phase 1 성공 기준은 기능 수가 아니라 end-to-end 증명이다.

1. 권리 동의가 있는 테스트 보이스 1개 이상을 학습한다.
2. checkpoint와 retrieval index를 생성한다.
3. 권리 확인된 원본 보컬 1개 이상을 변환한다.
4. 원본 멜로디와 리듬 보존을 확인한다.
5. 목표 보이스 유사도를 주관 평가로 확인한다.
6. 학습 데이터, 모델, 입력, 옵션, 결과, 피드백, 감사 이벤트를 추적한다.
7. 데이터 부족, F0 실패, 분리 품질 저하, 학습 실패 같은 실패 케이스를 기록한다.

## 11. 설계 시사점

- UI와 API는 모델 중심이 아니라 프로젝트, 보이스 모델, 입력 보컬, 변환 결과, 품질 피드백 중심으로 설계한다.
- 학습과 변환은 모두 비동기 작업으로 모델링한다.
- 파일 스토리지는 원본, 전처리 결과, 모델 아티팩트, 변환 출력, preview mix를 구분한다.
- 동의, 소유권, 모델 상태, 정책, 감사 검사는 application 계층의 공통 gate로 둔다.
- 모델 runtime은 제품 워크플로와 격리해 실제 모델 다운로드 없이도 정책과 추적성을 테스트할 수 있게 한다.
- 다운로드, preview, 삭제 요청은 모두 감사 이벤트 대상이다.

## 12. 참고 자료

- RVC WebUI: https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI
- RVC CLI: https://rvc-cli.pages.dev/Usage/rvc
- RMVPE 논문: https://arxiv.org/abs/2306.15412
- FTC AI-enabled Voice Cloning: https://www.ftc.gov/policy/advocacy-research/tech-at-ftc/2024/04/approaches-address-ai-enabled-voice-cloning
- Spotify AI 음악 보호 정책 발표: https://newsroom.spotify.com/2025-09-25/spotify-strengthens-ai-protections/
- 대한민국 인공지능기본법 시행 정책브리핑: https://www.korea.kr/news/policyNewsView.do?newsId=148958380
