from fastapi import APIRouter

from rvc_vocal_to_voice.api.v1 import (
    admin,
    consents,
    conversion_jobs,
    feedback,
    generated_audio,
    health,
    input_audio,
    separation_jobs,
    training_jobs,
    voice_datasets,
    voice_models,
)

router = APIRouter()
router.include_router(health.router, tags=["health"])
router.include_router(consents.router, prefix="/consents", tags=["consents"])
router.include_router(voice_datasets.router, prefix="/voice-datasets", tags=["voice-datasets"])
router.include_router(training_jobs.router, prefix="/training-jobs", tags=["training-jobs"])
router.include_router(voice_models.router, prefix="/voice-models", tags=["voice-models"])
router.include_router(input_audio.router, prefix="/input-audio", tags=["input-audio"])
router.include_router(separation_jobs.router, prefix="/separation-jobs", tags=["separation-jobs"])
router.include_router(conversion_jobs.router, prefix="/conversion-jobs", tags=["conversion-jobs"])
router.include_router(generated_audio.router, prefix="/generated-audio", tags=["generated-audio"])
router.include_router(feedback.router, prefix="/feedback", tags=["feedback"])
router.include_router(admin.router, prefix="/admin", tags=["admin"])
