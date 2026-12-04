from __future__ import annotations

import hashlib
import json
import uuid
from pathlib import Path

from fastapi import Depends, FastAPI, File, HTTPException, UploadFile
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

from backend.app.audio_analysis import AudioValidationError, analyze_pcm_wav
from backend.app.music_plan import make_plan
from backend.app.store import ProjectStore

app = FastAPI(
    title="Arabic Music AI API",
    version="0.2.0",
    description="Local development API. Generation is unavailable until a licensed model is configured.",
)
MAX_AUDIO_UPLOAD_BYTES = 25 * 1024 * 1024


class GenerateRequest(BaseModel):
    prompt: str = Field(min_length=1, max_length=4000)
    instrumental: bool = False


class CreateProjectRequest(BaseModel):
    name: str = Field(min_length=1, max_length=120, strip_whitespace=True)


def get_store() -> ProjectStore:
    return ProjectStore()


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "arabic-music-ai-api"}


@app.get("/api/v1/capabilities")
def capabilities() -> dict[str, object]:
    return {
        "music_plan": True,
        "wav_analysis": True,
        "local_projects": True,
        "wav_upload": True,
        "generation": False,
        "generation_reason": "MODEL_NOT_AVAILABLE",
    }


@app.get("/api/v1/models/status")
def model_status() -> dict[str, str]:
    return {"status": "NOT_INSTALLED", "engine": "ACE-Step adapter not configured"}


@app.post("/api/v1/music/plan")
def music_plan(request: GenerateRequest) -> dict[str, object]:
    return make_plan(request.prompt, request.instrumental)


@app.post("/api/v1/music/generate")
def generate_music(_request: GenerateRequest) -> None:
    raise HTTPException(
        status_code=503,
        detail={"code": "MODEL_NOT_AVAILABLE", "message": "Install and verify a licensed generation model first."},
    )


@app.post("/api/v1/projects", status_code=201)
def create_project(request: CreateProjectRequest, store: ProjectStore = Depends(get_store)) -> dict[str, object]:
    return store.create_project(str(uuid.uuid4()), request.name)


@app.get("/api/v1/projects")
def list_projects(store: ProjectStore = Depends(get_store)) -> dict[str, object]:
    return {"items": store.list_projects()}


@app.get("/api/v1/projects/{project_id}")
def get_project(project_id: str, store: ProjectStore = Depends(get_store)) -> dict[str, object]:
    project = store.get_project(project_id)
    if project is None:
        raise HTTPException(status_code=404, detail={"code": "PROJECT_NOT_FOUND"})
    return project


@app.get("/api/v1/projects/{project_id}/assets")
def list_project_assets(project_id: str, store: ProjectStore = Depends(get_store)) -> dict[str, object]:
    if store.get_project(project_id) is None:
        raise HTTPException(status_code=404, detail={"code": "PROJECT_NOT_FOUND"})
    return {"items": store.list_audio_assets(project_id)}


@app.post("/api/v1/projects/{project_id}/assets", status_code=201)
async def upload_wav(
    project_id: str,
    file: UploadFile = File(...),
    store: ProjectStore = Depends(get_store),
) -> dict[str, object]:
    if store.get_project(project_id) is None:
        raise HTTPException(status_code=404, detail={"code": "PROJECT_NOT_FOUND"})
    original_name = Path(file.filename or "audio.wav").name[:255]
    if Path(original_name).suffix.casefold() != ".wav":
        raise HTTPException(status_code=415, detail={"code": "UNSUPPORTED_AUDIO_FORMAT", "expected": "PCM WAV"})

    content = await file.read(MAX_AUDIO_UPLOAD_BYTES + 1)
    await file.close()
    if len(content) > MAX_AUDIO_UPLOAD_BYTES:
        raise HTTPException(status_code=413, detail={"code": "FILE_TOO_LARGE", "max_bytes": MAX_AUDIO_UPLOAD_BYTES})
    if not content:
        raise HTTPException(status_code=422, detail={"code": "EMPTY_FILE"})

    asset_id = str(uuid.uuid4())
    storage_name = f"{asset_id}.wav"
    final_path = store.audio_root / storage_name
    temporary_path = store.audio_root / f".{asset_id}.upload"
    try:
        temporary_path.write_bytes(content)
        analysis = analyze_pcm_wav(temporary_path)
        temporary_path.replace(final_path)
        asset = store.register_audio_asset(
            asset_id=asset_id,
            project_id=project_id,
            original_name=original_name,
            storage_name=storage_name,
            content_type="audio/wav",
            size_bytes=len(content),
            sha256=hashlib.sha256(content).hexdigest(),
            analysis_json=json.dumps(analysis, separators=(",", ":")),
        )
    except AudioValidationError as exc:
        temporary_path.unlink(missing_ok=True)
        raise HTTPException(status_code=422, detail={"code": "INVALID_PCM_WAV", "message": str(exc)}) from exc
    except Exception:
        temporary_path.unlink(missing_ok=True)
        final_path.unlink(missing_ok=True)
        raise
    return {**asset, "analysis": analysis}


@app.get("/api/v1/projects/{project_id}/assets/{asset_id}")
def download_audio_asset(project_id: str, asset_id: str, store: ProjectStore = Depends(get_store)) -> FileResponse:
    asset = store.get_audio_asset(project_id, asset_id)
    if asset is None:
        raise HTTPException(status_code=404, detail={"code": "ASSET_NOT_FOUND"})
    # storage_name is generated by the server, not supplied by the request.
    file_path = store.audio_root / asset["storage_name"]
    if not file_path.is_file():
        raise HTTPException(status_code=410, detail={"code": "ASSET_FILE_MISSING"})
    return FileResponse(file_path, media_type="audio/wav", filename=f"{asset_id}.wav")
