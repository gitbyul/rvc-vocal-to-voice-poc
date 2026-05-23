from sqlalchemy.orm import Session

from rvc_vocal_to_voice.storage.models.consent import Consent


class ConsentRepository:
    def __init__(self, session: Session) -> None:
        self.session = session

    def get(self, consent_id: str) -> Consent | None:
        return self.session.get(Consent, consent_id)
