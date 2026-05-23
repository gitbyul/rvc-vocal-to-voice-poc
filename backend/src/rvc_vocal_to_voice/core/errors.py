class ApplicationError(Exception):
    """Base error for application-level failures."""


class PolicyViolationError(ApplicationError):
    """Raised when consent, ownership, model state, or download policy blocks an action."""
