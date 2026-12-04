# API Specification (implemented local foundation)

Base prefix: `/api/v1`. OpenAPI/Swagger UI: `/openapi.json` and `/docs` while running locally.

| Method | Path | Purpose | Current behavior |
|---|---|---|---|
| GET | `/health` | Liveness | Returns service status |
| GET | `/api/v1/capabilities` | Client capability discovery | Declares measured PCM WAV analysis and local projects; generation unavailable |
| GET | `/api/v1/models/status` | Model state | Returns `NOT_INSTALLED` |
| POST | `/api/v1/music/plan` | Extract explicit prompt hints | Deterministic parser; unknown values remain unknown |
| POST | `/api/v1/music/generate` | Generation request | HTTP 503 `MODEL_NOT_AVAILABLE`; no job/audio is fabricated |
| POST | `/api/v1/projects` | Create local project | SQLite-backed local project |
| GET | `/api/v1/projects` | List local projects | SQLite-backed local list |
| GET | `/api/v1/projects/{project_id}` | Retrieve project | 404 if missing |
| POST | `/api/v1/projects/{project_id}/assets` | Upload audio | Up to 25 MiB, PCM WAV only, measured before registration |
| GET | `/api/v1/projects/{project_id}/assets` | List assets | Project-scoped metadata and analysis |
| GET | `/api/v1/projects/{project_id}/assets/{asset_id}` | Download asset | Project-scoped WAV download |

Project request: `{ "name": "..." }` (1–120 chars). Audio upload field: `file`; non-WAV and malformed WAV are rejected. Default data directory is `.arabic-music-data`, configurable with `ARABIC_MUSIC_DATA_DIR`. Storage keys are server-generated and audio is stored outside SQLite.

**Security boundary:** this foundation has no user authentication or multi-tenant authorization. Do not expose it to untrusted networks or treat project-scoped IDs as user access control. Bind the service to localhost. Authentication and tenant isolation are release blockers.
