from sqlalchemy.orm import Session


class VoiceModelRepository:
    def __init__(self, session: Session) -> None:
        self.session = session
