from enum import StrEnum


class ConsentStatus(StrEnum):
    ACTIVE = "active"
    WITHDRAWN = "withdrawn"


class JobStatus(StrEnum):
    QUEUED = "queued"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELED = "canceled"


class VoiceModelStatus(StrEnum):
    TRAINING = "training"
    ACTIVE = "active"
    DISABLED = "disabled"
    DELETED = "deleted"
    WITHDRAWN = "withdrawn"


class ArtifactKind(StrEnum):
    VOICE_SAMPLE = "voice_sample"
    PROCESSED_SEGMENT = "processed_segment"
    MODEL_CHECKPOINT = "model_checkpoint"
    RETRIEVAL_INDEX = "retrieval_index"
    INPUT_AUDIO = "input_audio"
    SEPARATED_VOCAL = "separated_vocal"
    SEPARATED_INSTRUMENTAL = "separated_instrumental"
    CONVERTED_VOCAL = "converted_vocal"
    PREVIEW_MIX = "preview_mix"
