# Development Roadmap (incremental status)

Each phase needs implementation, tests, acceptance evidence, and a limitations update.

1. Requirements and architecture — initial docs delivered; review pending.
2. Repository audit — initial audit completed (README-only baseline); deeper license/history review pending.
3. Android project setup — Compose starter configuration delivered; Gradle build unverified.
4. Backend foundation — health/capability/plan/model status endpoints delivered; test execution pending.
5. Authentication and database — local SQLite project/asset schema implemented; authentication, PostgreSQL, migrations and tenant isolation still pending.
6. Audio file management — PCM WAV upload, size/type validation, hash, analysis, local storage, list and download implemented; tests written but not executed.
7. Job queue and workers — pending.
8. ACE-Step integration — blocked on upstream license/API/hardware validation and weights.
9. Music intelligence — deterministic explicit-hint parser only; full music intelligence pending.
10. Voice recording — pending.
11. Vocal analysis — partial standard-library PCM metrics; F0/BPM/LUFS/onsets pending.
12. Alignment — pending.
13. Demucs — pending license/runtime verification.
14. Arrangement — pending.
15. Drum engine — pending.
16. Mixing — pending.
17. Mastering — pending.
18. Colab deployment — pending; never present Colab as durable hosting.
19. Security and performance — pending; current backend is local-only without auth.
20. Automated tests — tests added for project persistence and safe WAV upload; no tests have been executed in this environment.
21. Android Studio integration — starter project delivered; build pending.
22. APK build — pending.
23. Installation/device testing — pending.
24. Release — pending license, security, test, build and device evidence.
