import pytest

from rvc_vocal_to_voice.domain.entities import ConsentRecord, VoiceModel
from rvc_vocal_to_voice.domain.enums import ConsentStatus, VoiceModelStatus
from rvc_vocal_to_voice.domain.errors import ConsentRequiredError, VoiceModelUnavailableError
from rvc_vocal_to_voice.domain.policies import require_active_consent, require_active_voice_model


def test_require_active_consent_allows_active_record():
    consent = ConsentRecord(
        id="consent-1",
        actor_id="actor-1",
        policy_version="v1",
        scope="training",
        status=ConsentStatus.ACTIVE,
    )

    require_active_consent(consent)


def test_require_active_consent_blocks_withdrawn_record():
    consent = ConsentRecord(
        id="consent-1",
        actor_id="actor-1",
        policy_version="v1",
        scope="training",
        status=ConsentStatus.WITHDRAWN,
    )

    with pytest.raises(ConsentRequiredError):
        require_active_consent(consent)


def test_require_active_voice_model_blocks_disabled_model():
    model = VoiceModel(
        id="model-1",
        owner_id="actor-1",
        status=VoiceModelStatus.DISABLED,
        consent_id="consent-1",
    )

    with pytest.raises(VoiceModelUnavailableError):
        require_active_voice_model(model)
