from rvc_vocal_to_voice.domain.entities import ConsentRecord, VoiceModel
from rvc_vocal_to_voice.domain.enums import ConsentStatus, VoiceModelStatus
from rvc_vocal_to_voice.domain.errors import ConsentRequiredError, VoiceModelUnavailableError


def require_active_consent(consent: ConsentRecord) -> None:
    if consent.status != ConsentStatus.ACTIVE:
        raise ConsentRequiredError("active consent is required")


def require_active_voice_model(model: VoiceModel) -> None:
    if model.status != VoiceModelStatus.ACTIVE:
        raise VoiceModelUnavailableError("voice model must be active")
