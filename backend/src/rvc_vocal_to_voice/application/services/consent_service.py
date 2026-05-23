from rvc_vocal_to_voice.domain.entities import ConsentRecord
from rvc_vocal_to_voice.domain.policies import require_active_consent


class ConsentService:
    def ensure_training_allowed(self, consent: ConsentRecord) -> None:
        require_active_consent(consent)
