# Arabic Music AI — English README

Initial foundation for an Arabic-first music-production platform. The current release provides a small FastAPI API, deterministic prompt hint extraction, PCM WAV measurements, and a native Android Compose starter.

No generation model or licensed weights are included. Generation correctly fails with `MODEL_NOT_AVAILABLE`. This is not yet a production service, complete music studio, or verified APK. Authentication, database, workers, uploads, real generation, audio DSP workflows, and device verification remain outstanding.

Backend: `python -m pip install -e '.[test]' && uvicorn backend.app.main:app --reload`. Tests: `pytest`. Android instructions: `docs/ANDROID_STUDIO_SETUP.md`, `docs/BUILD_APK.md`. Current verification truth: `docs/BUILD_VERIFICATION.md`.
