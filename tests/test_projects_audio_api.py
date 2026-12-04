from __future__ import annotations

import io
import wave

from fastapi.testclient import TestClient

from backend.app.main import app, get_store
from backend.app.store import ProjectStore


def wav_bytes() -> bytes:
    buffer = io.BytesIO()
    with wave.open(buffer, "wb") as out:
        out.setnchannels(1)
        out.setsampwidth(2)
        out.setframerate(8000)
        out.writeframes((1234).to_bytes(2, "little", signed=True) * 800)
    return buffer.getvalue()


def test_local_projects_persist_and_are_retrievable(tmp_path) -> None:
    app.dependency_overrides[get_store] = lambda: ProjectStore(tmp_path)
    try:
        client = TestClient(app)
        created = client.post("/api/v1/projects", json={"name": "جلسة تجريبية"})
        assert created.status_code == 201
        project = created.json()
        assert client.get(f"/api/v1/projects/{project['id']}").json()["name"] == "جلسة تجريبية"
        # A fresh store instance reads the same SQLite database.
        assert client.get("/api/v1/projects").json()["items"][0]["id"] == project["id"]
    finally:
        app.dependency_overrides.clear()


def test_pcm_wav_upload_is_validated_measured_stored_and_downloadable(tmp_path) -> None:
    app.dependency_overrides[get_store] = lambda: ProjectStore(tmp_path)
    try:
        client = TestClient(app)
        project = client.post("/api/v1/projects", json={"name": "Audio"}).json()
        response = client.post(
            f"/api/v1/projects/{project['id']}/assets",
            files={"file": ("voice.wav", wav_bytes(), "audio/wav")},
        )
        assert response.status_code == 201
        asset = response.json()
        assert asset["analysis"]["sample_rate_hz"] == 8000
        assert asset["analysis"]["duration_seconds"] == 0.1
        assert len(asset["sha256"]) == 64
        assert client.get(f"/api/v1/projects/{project['id']}/assets").json()["items"][0]["id"] == asset["id"]
        downloaded = client.get(f"/api/v1/projects/{project['id']}/assets/{asset['id']}")
        assert downloaded.status_code == 200
        assert downloaded.content == wav_bytes()
    finally:
        app.dependency_overrides.clear()


def test_upload_rejects_non_wav_and_invalid_wav(tmp_path) -> None:
    app.dependency_overrides[get_store] = lambda: ProjectStore(tmp_path)
    try:
        client = TestClient(app)
        project = client.post("/api/v1/projects", json={"name": "Audio"}).json()
        base = f"/api/v1/projects/{project['id']}/assets"
        assert client.post(base, files={"file": ("x.mp3", b"audio", "audio/mpeg")}).status_code == 415
        assert client.post(base, files={"file": ("x.wav", b"not wav", "audio/wav")}).status_code == 422
    finally:
        app.dependency_overrides.clear()


def test_assets_cannot_be_fetched_through_another_project_id(tmp_path) -> None:
    app.dependency_overrides[get_store] = lambda: ProjectStore(tmp_path)
    try:
        client = TestClient(app)
        first = client.post("/api/v1/projects", json={"name": "One"}).json()
        second = client.post("/api/v1/projects", json={"name": "Two"}).json()
        uploaded = client.post(
            f"/api/v1/projects/{first['id']}/assets",
            files={"file": ("voice.wav", wav_bytes(), "audio/wav")},
        ).json()
        assert client.get(f"/api/v1/projects/{second['id']}/assets/{uploaded['id']}").status_code == 404
    finally:
        app.dependency_overrides.clear()
