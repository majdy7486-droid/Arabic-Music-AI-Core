# Arabic Music AI Core

Arabic Music AI is a staged, safety-conscious monorepository for an Arabic/Western music-production platform. The current checked-in implementation is a foundation, not a finished production product or APK.

## Current verified scope

- FastAPI backend foundation with health, capability, explicit model-status, and deterministic music-plan endpoints.
- Standard-library WAV analyzer that reports measured duration, peak, RMS, and clipping; loudness metrics it does not calculate are reported as unknown.
- Native Android Compose starter screen and project configuration.
- Backend unit tests and architecture/security/build documentation.

## Important limitations

No generation model or licensed weights are bundled. Music generation returns `MODEL_NOT_AVAILABLE`; no fake audio or success status is produced. Authentication, PostgreSQL, persistent projects, workers, upload/storage, full recording/editing, mastering, and an installable verified APK are not implemented yet. Android build requires Android SDK/Gradle tooling; this repository currently does not include a Gradle wrapper JAR.

## Backend quick start

```bash
python -m venv .venv
. .venv/bin/activate  # Windows: .venv\\Scripts\\activate
python -m pip install -e '.[test]'
uvicorn backend.app.main:app --reload
```

Open `http://127.0.0.1:8000/docs`. Run `pytest` from the repository root.

## Android

See `docs/ANDROID_STUDIO_SETUP.md` and `docs/BUILD_APK.md`. Do not treat a configured Gradle project as a built or device-tested APK.

## Documentation

Architecture, requirements, API, database direction, security, roadmap, and test strategy live under `docs/`. See `docs/BUILD_REPORT.md` for current scope and verification caveats.
