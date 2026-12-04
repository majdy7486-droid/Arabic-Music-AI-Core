# API Specification (foundation)

Base prefix: `/api/v1`. Interactive schema: `/docs` when the local FastAPI service is running.

| Method | Path | Purpose | Current behavior |
|---|---|---|---|
| GET | `/health` | Liveness | Returns service status |
| GET | `/api/v1/capabilities` | Client capability discovery | Declares plan and WAV analysis available; generation unavailable |
| GET | `/api/v1/models/status` | Model state | Returns `NOT_INSTALLED` |
| POST | `/api/v1/music/plan` | Extract explicit prompt hints | Deterministic parser; unknown values remain unknown |
| POST | `/api/v1/music/generate` | Generation request | HTTP 503 `MODEL_NOT_AVAILABLE`; no job/audio is fabricated |

Plan request: `{ "prompt": "...", "instrumental": false }`; prompt length 1–4000. Authentication, versioned schemas, project/audio/job endpoints, upload limits, and streaming progress are future work and must be designed before public deployment.
