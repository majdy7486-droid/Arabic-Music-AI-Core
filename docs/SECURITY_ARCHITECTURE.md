# Security Architecture

## Current security posture
This is a local development foundation, not a production-ready public API. It has no authentication, authorization, rate limiting, database, upload endpoint, or TLS termination. Bind only to localhost or a trusted development network.

## Required before public deployment
- HTTPS at a maintained reverse proxy; secure secrets from environment/secret manager, never APK or Git.
- Argon2id password hashing, short-lived signed access tokens, refresh-token rotation/revocation, secure device storage.
- Per-route authorization and ownership-scoped DB access; test cross-user access denial.
- Strict request schemas, upload size/type/content validation, malware strategy, opaque storage keys, path traversal protection.
- Rate limits, timeouts, worker isolation, resource quotas, audit minimization, dependency scanning, backups and restore drills.
- CORS allowlist and security headers; no permissive wildcard production configuration.
- Model/artifact integrity verification and license review before download/use.

No claim of production security is made for this foundation.
