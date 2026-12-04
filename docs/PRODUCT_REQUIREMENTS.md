# Product Requirements (incremental)

## Product goal
An Arabic-first Android music-production companion for planning, recording, analyzing, generating, and exporting music, with a backend/GPU worker for expensive inference.

## Foundation release requirements
- Provide service health and declared capabilities.
- Parse only explicit prompt hints without pretending to understand missing values.
- Analyze readable PCM WAV files and report measurable values only.
- Clearly report that generation is unavailable until a licensed model is installed.
- Provide a native Android Compose application shell.

## Target product requirements
- Arabic RTL and English localization; accessible light/dark UI.
- Account and ownership-safe project and audio management.
- Background jobs with truthful progress, cancellation, logs, and retry policy.
- Recording/import/playback with preservation of original audio.
- Measured audio analysis and separated stems only when actual engine results are validated.
- Generation only through verified licensed model adapters.
- Export validation and project restore.

## Acceptance rule
A feature is complete only after implementation, automated tests, and documented verification. A UI control or mocked response does not constitute a working feature. GPU-dependent requirements remain unaccepted until run with a supported real model and hardware.
