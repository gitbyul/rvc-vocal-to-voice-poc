from sqlalchemy.orm import Session


class JobRepository:
    def __init__(self, session: Session) -> None:
        self.session = session
