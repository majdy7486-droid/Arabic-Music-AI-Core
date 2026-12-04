from __future__ import annotations

from enum import Enum
from typing import Annotated

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from backend.app.music_plan import make_plan

app = FastAPI(
    title="Arabic Music AI API",
    version="0.1.0",
    description="Foundation API. Generation is unavailable until a licensed model is configured.",
)


class ModelStatus(str, Enum):
    not_installed = "NOT_INSTALLED"
    unavailable = "MODEL_NOT_AVAILABLE"


class GenerateRequest(BaseModel):
    prompt: Annotated[str, Field(min_length=1, max_length=4000)]
    instrumental: bool = False


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "arabic-music-ai-api"}


@app.get("/api/v1/capabilities")
def capabilities() -> dict[str, object]:
    return {
        "music_plan": True,
        "wav_analysis": True,
        "generation": False,
        "generation_reason": "MODEL_NOT_AVAILABLE",
    }


@app.get("/api/v1/models/status")
def model_status() -> dict[str, str]:
    # No model weights are bundled or loaded by this foundation release.
    return {"status": ModelStatus.not_installed.value, "engine": "ACE-Step adapter not configured"}


@app.post("/api/v1/music/plan")
def music_plan(request: GenerateRequest) -> dict[str, object]:
    return make_plan(request.prompt, request.instrumental)


@app.post("/api/v1/music/generate")
def generate_music(_request: GenerateRequest) -> None:
    # Fail explicitly rather than returning a fabricated job or audio asset.
    raise HTTPException(
        status_code=503,
        detail={"code": "MODEL_NOT_AVAILABLE", "message": "Install and verify a licensed generation model first."},
    )
