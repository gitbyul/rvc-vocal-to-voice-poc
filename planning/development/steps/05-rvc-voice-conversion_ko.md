# G5 RVC Voice Conversion Engine

## 목표

준비된 vocal stem을 active RVC 보이스 모델로 변환해 `converted_vocal.wav`를 생성한다.

## 작업 범위

- `preview`, `balanced`, `quality` preset을 제공한다.
- 변환 옵션, 모델 버전, 입력 vocal hash, output artifact를 Job에 연결한다.
- 모델 disabled/deleted/withdrawn 상태에서는 변환을 차단한다.

## 핵심 옵션

```text
transpose 또는 f0_up_key
f0_method: rmvpe | pm | harvest | crepe
index_rate
protect
filter_radius
rms_mix_rate
resample_sr
f0_file
```

## 기본값

```json
{
  "preset": "balanced",
  "transpose": 0,
  "f0_method": "rmvpe",
  "index_rate": 0.65,
  "protect": 0.33,
  "filter_radius": 3,
  "rms_mix_rate": 0.25,
  "resample_sr": 0
}
```

## 완료 조건

- active 보이스 모델과 vocal stem으로 `converted_vocal.wav`가 생성된다.
- 같은 입력/모델/옵션으로 재실행해도 artifact 충돌 없이 attempt별 결과가 저장된다.
- 모델 weight/index/sample rate/f0 설정 불일치가 검출된다.

## 검증

```bash
./scripts/verify.sh
```

