from rvc_vocal_to_voice.domain.entities import ConsentRecord, VoiceModel
from rvc_vocal_to_voice.domain.policies import require_active_consent, require_active_voice_model


class ConversionService:
    def ensure_conversion_allowed(self, consent: ConsentRecord, model: VoiceModel) -> None:
        require_active_consent(consent)
        require_active_voice_model(model)
