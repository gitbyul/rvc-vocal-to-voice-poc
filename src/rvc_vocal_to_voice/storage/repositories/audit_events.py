from sqlalchemy.orm import Session


class AuditEventRepository:
    def __init__(self, session: Session) -> None:
        self.session = session
