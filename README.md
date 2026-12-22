# Agent Bazaar — Play Store preparation (zero cost)

Everything prepared locally. **Nothing uploaded to Play** — parent does the
GitHub + Play web steps (see `docs/ONE_SECRET_WORKFLOW_INSTRUCTIONS.md`).

| Piece | Where | Status |
|---|---|---|
| Web app packaged copy (+privacy link, SW native guard) | `www/` | ✅ synced by `sync_www.py` |
| Privacy policy page | `www/privacy.html` (+ copy in source for deploy) | ✅ host live before submit |
| Capacitor Android project (8.7.1, SDK 36, min 24, v1.0.0) | `android/` | ✅ scaffold |
| Signing fail-fast + CI AAB workflow | `android/app/build.gradle`, `.github/workflows/` | ✅ one-secret, Rishi adds `ANDROID_KEYSTORE_PASSWORD` himself |
| Store assets icon/feature/screenshots | `store-assets/`, `android/assets-src/*.png.b64` | ✅ labeled previews, real captures before production |
| Listing copy | `docs/PLAY_STORE_LISTING.md` | ✅ |
| Console answers / Data Safety | `docs/PLAY_CONSOLE_ANSWERS.md` | ✅ ⚠️ Play Billing policy risk flagged there |
| Static audit | `tests/audit.mjs` | ✅ run before every build |

Rebuild after source changes:
`python3 make_store_assets.py && python3 sync_www.py && node tests/audit.mjs`
Package: `com.rishijaishankarjayapriya.agentbazaar` · App: Agent Bazaar ·
Free download, no ads, paid digital services in-app (see policy risk doc).
