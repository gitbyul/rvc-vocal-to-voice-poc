# RVC/Singing Voice Conversion 모델 조사

## 1. 조사 목적

고객 요구는 "학습한 사람의 목소리로 노래를 부르게 하는 것"이다. 따라서 모델 후보는 RVC 및 Singing Voice Conversion 계열을 기준으로 조사한다.

## 2. 기술 구분

### RVC / Voice Conversion

원본 음성 또는 보컬 오디오를 입력하고, 해당 오디오의 내용, 피치, 타이밍을 유지하면서 목표 화자의 음색으로 변환한다.

### Singing Voice Conversion

Voice Conversion 중에서도 노래를 대상으로 한다. 원본 노래의 멜로디, 리듬, 가사 발음을 보존해야 하므로 피치 추출과 보컬 분리 품질이 중요하다.

## 3. 1차 후보

### RVC-Project / Retrieval-based-Voice-Conversion-WebUI

요약: Phase 1 POC의 기준 후보.

적합한 이유:

- RVC 기반 보이스 변환의 대표적인 오픈소스 구현체다.
- 적은 데이터로도 보이스 변환 모델을 만들 수 있는 워크플로우를 제공한다.
- 학습, feature 추출, index 생성, 추론까지 전체 흐름이 있다.
- 노래 커버와 보컬 변환 사례가 많다.

제약:

- 학습은 GPU가 사실상 필요하다.
- 설치와 의존성 관리가 복잡할 수 있다.
- 권리 보호와 서비스화 계층은 별도로 만들어야 한다.

권장:

- Phase 1 POC의 기준 엔진으로 사용한다.
- UI는 그대로 쓰지 말고 내부 파이프라인과 CLI/API 호출을 래핑한다.
- 학습은 비동기 작업으로 설계한다.

### Applio

요약: RVC 기반 사용자 친화형 구현체 후보.

적합한 이유:

- RVC 사용성을 개선한 계열로 검토 가치가 있다.
- 모델 학습과 추론을 제품화할 때 참고할 수 있는 UI/워크플로우가 있다.

제약:

- 버전별 라이선스와 의존성 확인이 필요하다.
- 기준 구현체로 쓰기 전에 재현성 검증이 필요하다.

권장:

- RVC WebUI와 비교하는 보조 후보로 둔다.

### so-vits-svc

요약: Singing Voice Conversion 계열 참고 후보.

적합한 이유:

- 노래 보컬 변환 목적에 가까운 SVC 프로젝트다.
- 피치와 가창 표현을 다루는 참고 자료로 유용하다.

제약:

- 저장소 상태와 유지보수 수준을 확인해야 한다.
- RVC 대비 제품화 사례와 도구 생태계가 다를 수 있다.

권장:

- RVC 결과 품질이 부족할 때 비교 후보로 검토한다.

## 4. Phase 1 권장 기술 구성

### 학습 파이프라인

1. 보이스 데이터 업로드
2. 오디오 검증
3. 전처리 및 세그먼트 분할
4. pitch extraction
5. feature extraction
6. RVC 모델 training
7. retrieval index 생성
8. 모델 등록

### 변환 파이프라인

1. 원본 노래 또는 보컬 업로드
2. 보컬 분리
3. 보컬 입력 정규화
4. 목표 보이스 모델 선택
5. f0 method, transpose, index rate, protect 등 옵션 설정
6. RVC inference
7. 후처리
8. stem 및 preview mix 생성

## 5. 인프라 전제

RVC는 "학습"이 핵심이다. 따라서 GPU 없이 전체 POC를 현실적으로 운영하기 어렵다.

권장 전제:

- 학습: GPU 서버 또는 클라우드 GPU 필요
- 추론: 짧은 샘플은 CPU도 가능할 수 있으나, 실사용 POC는 GPU 권장
- 작업 처리: 비동기 큐 필수
- 파일 처리: 원본, 전처리, 모델, index, 변환 결과 저장소 분리

## 6. 품질 평가 기준

- 목표 보이스 유사도
- 원본 멜로디 보존
- 음정 안정성
- 발음 보존
- 노이즈 및 artifact
- 고음/저음 구간 안정성
- 보컬 분리 잔여 반주 노이즈
- 사용자 주관 만족도

## 7. 권리 및 안전 요구

- 본인 또는 권리 확보 목소리만 학습 가능
- 원본 노래 업로드 권리 확인
- 변환 결과의 외부 공개/상업 이용 제한
- AI 변환 보컬임을 표시하는 정책 검토
- 삭제 요청 시 학습 데이터, 모델, index, 결과물 처리 정책 필요

## 8. 참고 소스

- RVC WebUI GitHub: https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI
- RVC WebUI License: https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI/blob/main/LICENSE
- so-vits-svc GitHub: https://github.com/svc-develop-team/so-vits-svc
- Retrieval Voice Conversion overview: https://github-wiki-see.page/m/Singing-voice-conversion/Overview/wiki/Retrieval-Voice-Conversion
