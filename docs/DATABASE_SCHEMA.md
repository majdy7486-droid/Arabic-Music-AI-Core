# Database Schema (target; not implemented yet)

The current backend is stateless and has no database. This document describes the intended relational model; it is not evidence that migrations exist.

- `users`: UUID PK, normalized unique email, password hash, timestamps, disabled state.
- `sessions`: UUID PK, user FK, refresh-token hash, expiry/revocation timestamps, device metadata.
- `projects`: UUID PK, owner FK, title, JSON settings, timestamps, soft-delete timestamp.
- `tracks`: UUID PK, project FK, type, ordering, gain/pan and serialized processing configuration.
- `audio_assets`: UUID PK, owner/project FKs, opaque storage key, media metadata, checksum, validation state; never store audio blobs in PostgreSQL.
- `jobs`: UUID PK, owner/project FKs, type, constrained state, progress, error code, retry count, timestamps.
- `job_events`: append-only job FK, sequence, event type, safe detail, timestamp.
- `stems`: UUID PK, source asset/job FKs, stem type, output asset FK.
- `models`: UUID PK, engine/version/license metadata, state, checksum, local artifact reference.
- `exports`: UUID PK, project/asset FKs, format, quality metadata, validation report.
- `audit_logs`: actor, action, resource, timestamp, minimized metadata.

Every user-owned table needs ownership-aware queries, foreign keys, deletion policy, and indexes. Migrations, constraints, backups, and tenant-isolation tests are required before production.
