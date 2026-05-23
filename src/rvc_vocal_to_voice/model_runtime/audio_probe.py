from dataclasses import dataclass


@dataclass(frozen=True)
class AudioProbeResult:
    duration_seconds: float
    sample_rate: int
    channels: int


class FakeAudioProbe:
    def inspect(self, artifact_id: str) -> AudioProbeResult:
        return AudioProbeResult(duration_seconds=0.0, sample_rate=44100, channels=1)
