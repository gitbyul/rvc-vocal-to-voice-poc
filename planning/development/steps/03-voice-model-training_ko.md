# G3 Voice Model Training Engine

## 목표

권리 확보된 목표 보이스 데이터셋에서 RVC inference weight와 FAISS retrieval index를 생성한다.

## 작업 범위

- 학습용 보이스 데이터셋 업로드와 검증을 구현한다.
- RVC 전처리, f0 추출, HuBERT feature 추출, training, FAISS index 생성을 비동기 Job으로 실행한다.
- RVC WebUI를 제품 UI로 쓰지 않고 runtime adapter 뒤에 격리한다.

## 권장 데이터 기준

- 권장 학습 데이터는 10~50분이다.
- 고품질, 저노이즈, 음색이 균일한 데이터는 5~10분도 가능하나 재현성을 보장하지 않는다.
- 1분 미만 데이터는 기본적으로 거부한다.
- 반주, 강한 리버브, 코러스, 더블링, 관객 소리, 클리핑은 감점 또는 거부한다.

## 필수 산출물

```text
voice_model.pth
added_*.index
model_manifest.json
training_report.json
dataset_qc_report.json
```

## 완료 조건

- 하나의 테스트 데이터셋으로 RVC weight와 FAISS index가 생성된다.
- 모델 상태가 `training -> active`로 전환된다.
- 실패 시 실패 단계와 내부 로그가 남는다.

## 검증

```bash
./scripts/verify.sh
```

- 노이즈 과다, 다중 화자, 데이터 부족, 파일 손상 케이스를 테스트한다.
- index 누락 시 inference 차단 또는 `index_rate=0` fallback 정책을 확인한다.

