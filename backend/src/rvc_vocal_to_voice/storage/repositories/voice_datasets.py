from sqlalchemy.orm import Session


class VoiceDatasetRepository:
    def __init__(self, session: Session) -> None:
        self.session = session
