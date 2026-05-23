class DomainError(Exception):
    """Base error for domain policy failures."""


class ConsentRequiredError(DomainError):
    """Raised when a workflow is missing active consent."""


class VoiceModelUnavailableError(DomainError):
    """Raised when a voice model state blocks conversion."""
