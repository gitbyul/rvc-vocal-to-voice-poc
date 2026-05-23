# G12 검증 자동화

## 목표

unit, integration, audio pipeline, GPU smoke 테스트를 분리하고 기본 CI는 GPU 없이 통과하도록 구성한다.

## 테스트 범위

```text
unit
  audio metadata probe
  path normalization
  artifact checksum
  state transition
  policy gate
  option validation

integration
  upload -> artifact
  job create -> enqueue
  cancel queued job
  retry failed job
  download permission

audio pipeline
  ffmpeg normalize
  align_audio_assets
  phase_inversion_postprocess
  clipping detection
  report generation

gpu smoke
  5초 source separation
  작은 RVC inference
  VRAM cleanup measurement
```

## 작업 범위

- 작은 fixture 오디오를 추가한다.
- 무거운 GPU 테스트는 `RUN_GPU_TESTS=1` 같은 opt-in 환경 변수로만 실행한다.
- 모델 weight가 없는 환경에서 테스트가 실패하지 않도록 mock adapter를 제공한다.

## 완료 조건

- `./scripts/verify.sh`가 문서/비GPU 테스트를 통과한다.
- GPU smoke 테스트 실행 방법이 문서화된다.

## 검증

```bash
./scripts/verify.sh
pytest
RUN_GPU_TESTS=1 pytest backend/tests/gpu
```
