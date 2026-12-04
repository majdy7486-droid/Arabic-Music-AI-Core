# Phase 03 continuation: Android local API connection

The native Android project now requires the Android Gradle wrapper and SDK verification to be completed locally. Use only the documented API contract and local HTTPS/LAN configuration.

## Next implementation notes

- Recordings remain user-protected: microphone permission, immutable original file, explicit derived outputs.
- Project and asset calls should require authenticated service URLs before network use.
- Never embed backend URLs, tokens, or secrets in source or resources.
- Worker-backed tasks must report real worker phases; no progress sleeps or fake completion.
- An APK is not produced by repository file edits.
