from sqlalchemy.orm import Session


class ArtifactRepository:
    def __init__(self, session: Session) -> None:
        self.session = session
