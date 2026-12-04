# Test Strategy

- Backend unit tests: request validation, deterministic prompt extraction, explicit model-unavailable response, PCM WAV metrics and malformed/empty input rejection.
- API integration tests: health, capability contract, model status, 503 generation behavior.
- Later backend tests: authentication, ownership isolation, DB migrations, file validation, job lifecycle/cancel/retry, rate limiting.
- Android: Compose navigation/accessibility/RTL, permissions, import/playback, API errors/offline state, export; instrumentation on emulator/device.
- AI: only on actual supported model/hardware; verify load, generated file readability, cancellation, OOM, invalid prompt. Skip and report blocked if unavailable—never substitute a fake success.
- Release: clean build, APK signature/package inspection, install/launch on target Android version, smoke workflow, checksums and reports.

Run backend tests from repository root with `pytest`. Tests have not been executed by the GitHub file-writing environment; see BUILD_REPORT.
