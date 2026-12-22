# Agent Bazaar one-secret workflow — parent/browser instructions

Prepared 2026-12-22. Local files ready; generic subagent cannot use live
browser, parent must do GitHub + Play steps via browser task. GitHub
connector cannot create repos / write `.github/workflows/*` (403 workflows
permission, verified on Rishu) — use GitHub web UI.

## State verified 2026-12-22

- Source snapshot: polled `~/workspace/agent-bazaar/` mtimes every 60s;
  files changed at 19:15–19:16 IST 2026-12-22, then quiet 4 minutes
  (confirmed 19:20 IST). Final mtimes (IST): index.html 19:15:50,
  app.js 19:16:09, core.js 19:15:43, sw.js 19:15:50,
  styles.css 18:41:38, manifest.webmanifest 18:47:07, icon.svg 18:22:54.
  If source changed after 19:20 IST, rerun `python3 sync_www.py` +
  `node tests/audit.mjs` before pushing.
- `python3 sync_www.py` synced `www/` (index 12,883 → 13,299 bytes; only
  differences: injected Privacy link + service-worker unregister guard).
  app.js/core.js/styles.css/privacy.html md5-identical to source.
  Packaged www includes FamPay UPI + email/UTR verification and
  email/password login markers from the latest source.
- Tests: `node tests/audit.mjs` **55 pass / 0 fail**; source
  `node tests/test.js` **208 pass / 0 fail**.
- Workflow YAML parses; only secret referenced: `ANDROID_KEYSTORE_PASSWORD`.
- PNG materialization from `android/assets-src/*.png.b64` verified locally:
  all decoded md5s match `store-assets/`; launcher mipmaps + ivory splash
  regenerate via Pillow in CI.
- Secret scan clean; no keystore/jks in repo folder; grep for the previous
  app's name returns nothing.
- `cap sync` not run locally (no node_modules in this folder by design);
  workflow runs `npm ci || npm install`, audit, then `npx cap sync android`
  before building — same as the proven pattern.

## Files prepared (repo root = `~/workspace/agent-bazaar-play/`)

- `.github/workflows/android-release.yml` — one-secret workflow.
- `sync_www.py` — repeatable source→www sync (privacy injection preserved).
- `make_store_assets.py` — PIL store-asset renderer (icon from icon.svg design).
- `android/assets-src/*.png.b64` — icon/maskable/feature/4 screenshots as
  base64 text so a text-only push still builds (workflow materializes PNGs,
  regenerates mipmaps/splash, wrapper jar via setup-gradle 8.14.3).
- `docs/PLAY_STORE_LISTING.md`, `docs/PLAY_CONSOLE_ANSWERS.md` — paste-ready
  listing + honest console answers (⚠️ Play Billing policy risk flagged).
- Binaries (PNG, gradle-wrapper.jar) need not be pushed — workflow
  regenerates them. `node_modules/` excluded (not present locally).

## Workflow behaviour

- Only secret: `ANDROID_KEYSTORE_PASSWORD`. Alias fixed:
  `agentbazaar-upload`. Key password = same secret. Rishi must choose a
  **NEW password, different from the other apps'**, 16+ chars
  letters+numbers+symbols, save it in a password manager, and **never
  change or delete it** after the first successful run.
- First run from `main` (workflow_dispatch): audit + cap sync, generates
  RSA-4096 keystore (validity 10000, dname CN=Rishi Jaishankar Jayapriya,
  O=Agent Bazaar, L=Salem, ST=Tamil Nadu, C=IN), encrypts
  AES-256-CBC+PBKDF2 200k, commits ONLY
  `android/keystore/agentbazaar-upload.keystore.enc` "[skip ci]", builds AAB.
- Later runs decrypt `.enc`, verify alias, same key. Tag run before `.enc`
  exists fails with clear instruction. Secret missing/<12 chars fails fast.
- Artifact `agentbazaar-release-aab` (30 days). Tag `v*` also attaches AAB
  to GitHub Release (public download for parent to grant to Play upload
  task, same trick as Rishu v1.1.0).
- versionCode 1 / versionName 1.0.0, SDK 36/min 24, Capacitor 8.7.1,
  package `com.rishijaishankarjayapriya.agentbazaar`, appName "Agent Bazaar",
  splash ivory `#f7f0e1`.

## Exact next browser steps (parent)

1. **Deploy privacy page first:** `~/workspace/agent-bazaar/privacy.html`
   is ready in source — deploy with the site and verify
   https://rishijaishankarjayapriya.github.io/agent-bazaar/privacy.html
   returns 200. Do not submit to Play before this is live.
2. GitHub web UI (signed in rishijaishankarjayapriya): create PUBLIC repo
   **`agent-bazaar-app`** (suggested name; confirm free) — create empty
   (no README/gitignore/license), then upload/push the text files from
   `~/workspace/agent-bazaar-play/` (exclude `*.png`, gradle-wrapper.jar;
   PNGs regenerate from `android/assets-src/*.png.b64`).
   `.github/workflows/android-release.yml` must be created via web UI
   (Add file → Create new file → path `.github/workflows/android-release.yml`,
   paste local file byte-for-byte, commit to main).
3. Repo → Settings → Secrets and variables → Actions → New repository
   secret: Name `ANDROID_KEYSTORE_PASSWORD`; **Rishi personally enters a
   NEW strong value** (different from the other apps) via takeover, never
   in chat. Show him the page, prefill name only. Remind him: save it,
   never change/delete it.
4. Actions → "Android release AAB (Agent Bazaar)" → Run workflow → branch
   main. Wait; verify: audit step green, encrypted-keystore commit
   appears, artifact `agentbazaar-release-aab` exists. On failure read
   logs, fix root cause, rerun — do not change the secret.
5. Tag release for downloadable AAB: create tag `v1.0.0` on main
   (Releases → Draft new release → tag v1.0.0 → publish) OR rerun workflow
   on tag; softprops attaches app-release.aab. Parent downloads,
   sha256-verifies, grants file to Play browser task (artifact zip alone
   is not grantable).
6. Play Console (rishuapp.official@gmail.com, developer
   8756344299992417375): Create app "Agent Bazaar: AI Agents", package
   `com.rishijaishankarjayapriya.agentbazaar`, App, Free, Productivity.
   Complete setup from `docs/PLAY_CONSOLE_ANSWERS.md` +
   `docs/PLAY_STORE_LISTING.md` (read originals first), store listing with
   store-assets icon/feature/4 screenshots (label AI-created/edited;
   screenshots are preview mockups — replace with real captures before
   production), App access test account + access code supplied by Rishi,
   closed testing Alpha track (India first), upload AAB, send for review.
   No production: 12 testers opted in × 14 days first, **and** the Play
   Billing decision in `docs/PLAY_CONSOLE_ANSWERS.md` must be resolved.
7. Tell Rishi clearly only when AAB actually uploaded + review status;
   remind: secret save pannu, change/delete pannadha.
