from __future__ import annotations

import wave

import pytest
from fastapi.testclient import TestClient

from backend.app.audio_analysis import AudioValidationError, analyze_pcm_wav
from backend.app.main import app
from backend.app.music_plan import make_plan

client = TestClient(app)


def test_health_and_capabilities_are_truthful() -> None:
    assert client.get("/health").json()["status"] == "ok"
    capabilities = client.get("/api/v1/capabilities").json()
    assert capabilities["generation"] is False
    assert capabilities["generation_reason"] == "MODEL_NOT_AVAILABLE"


def test_generation_fails_explicitly_when_model_missing() -> None:
    response = client.post("/api/v1/music/generate", json={"prompt": "Arabic instrumental"})
    assert response.status_code == 503
    assert response.json()["detail"]["code"] == "MODEL_NOT_AVAILABLE"


def test_prompt_parser_extracts_explicit_terms_and_bounds_bpm() -> None:
    plan = make_plan("Bayati Maqsum 96 BPM", instrumental=True)
    assert plan["maqam"] == "Bayati"
    assert plan["rhythm"] == "Maqsum"
    assert plan["bpm"] == 96
    assert plan["instrumental"] is True
    assert make_plan("song 999 BPM")["bpm"] is None


def test_wav_metrics_are_measured(tmp_path) -> None:
    path = tmp_path / "sample.wav"
    with wave.open(str(path), "wb") as out:
        out.setnchannels(1)
        out.setsampwidth(2)
        out.setframerate(8000)
        out.writeframes((1000).to_bytes(2, "little", signed=True) * 8000)
    report = analyze_pcm_wav(path)
    assert report["duration_seconds"] == 1.0
    assert report["sample_rate_hz"] == 8000
    assert 0.03 < report["peak"] < 0.031
    assert report["lufs"] is None


def test_invalid_wav_is_rejected(tmp_path) -> None:
    path = tmp_path / "bad.wav"
    path.write_text("not wav")
    with pytest.raises(AudioValidationError):
        analyze_pcm_wav(path)
