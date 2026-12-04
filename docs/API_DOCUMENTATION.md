# Database Schema (implemented local development store)

`backend/app/store.py` uses Python's SQLite library for a local single-user development foundation. It creates `projects` and `audio_assets`, enables foreign-key checks, applies name/size constraints, and indexes assets by project. Audio bytes are kept in a private local `audio/` directory, not the database. The store is configurable with `ARABIC_MUSIC_DATA_DIR` (default `.arabic-music-data`).

This is not the target production PostgreSQL schema. There are no users, sessions, ownership identities, migrations, backup automation, or tenant isolation. Never expose the current local API to untrusted clients. PostgreSQL, SQLAlchemy/Alembic migrations, authenticated ownership queries, backup/restore, and isolation tests remain required before multi-user use.

## Target schema

- `users`: UUID PK, normalized unique email, password hash, timestamps, disabled state.
- `sessions`: UUID PK, user FK, refresh-token hash, expiry/revocation timestamps, device metadata.
- `projects`: UUID PK, owner FK, title, JSON settings, timestamps, soft-delete timestamp.
- `tracks`: UUID PK, project FK, type, ordering, gain/pan and serialized processing configuration.
- `audio_assets`: UUID PK, owner/project FKs, opaque storage key, media metadata, checksum, validation state.
- `jobs`: UUID PK, owner/project FKs, type, constrained state, progress, error code, retry count, timestamps.
- `job_events`: append-only job FK, sequence, event type, safe detail, timestamp.
- `stems`, `models`, `exports`, and `audit_logs`: see architecture/roadmap for required fields.
