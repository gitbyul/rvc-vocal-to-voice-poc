from dataclasses import dataclass

from rvc_vocal_to_voice.domain.enums import ConsentStatus, VoiceModelStatus


@dataclass(frozen=True)
class ConsentRecord:
    id: str
    actor_id: str
    policy_version: str
    scope: str
    status: ConsentStatus


@dataclass(frozen=True)
class VoiceModel:
    id: str
    owner_id: str
    status: VoiceModelStatus
    consent_id: str
