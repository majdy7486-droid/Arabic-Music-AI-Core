# System Architecture

## Current foundation

```text
Android (Kotlin / Compose)      Future external client
             | HTTPS (deployment responsibility)
             v
      FastAPI API foundation
       |              |
 deterministic      PCM WAV
 music-plan parser  analyzer
             |
   model status = NOT_INSTALLED
```

The current API is deliberately local-first and stateless. It has no authentication, database, object storage, queue, worker, or generation model. Do not expose it to untrusted networks as a production service.

## Target architecture

- Android: Kotlin, Jetpack Compose, Material 3, coroutines, Retrofit/Ktor, Room for offline project metadata, DataStore for preferences, WorkManager for eligible client tasks, Android media APIs.
- API: FastAPI + Pydantic, SQLAlchemy/Alembic, PostgreSQL, short-lived JWT access tokens, object storage for audio.
- Workers: Redis-backed queue with isolated CPU/GPU workers; durable job state and progress events.
- Audio: validated ingest, immutable original assets, derived outputs, explicit DSP reports.
- AI: isolated engine adapters; ACE-Step is not bundled and is unavailable until upstream license, API, and weights are verified.

## Boundaries

The API validates requests and authorization, never trusts client paths, and delegates long-running inference to workers. The Android app must not contain credentials. Large audio is stored outside relational rows. Model and audio capabilities must report unavailable rather than simulate results.
