# نوتة · Nota

A personal task and deadline list. It runs two ways from the same `index.html`:

- **Web app (PWA)** on GitHub Pages: https://rahafv122-glitch.github.io/my-tasks/
- **iOS app** for the App Store, wrapped with [Capacitor](https://capacitorjs.com) in `ios/`.

Tasks are saved only on the device. Use **Backup** to get a restore link and **Restore** to paste one back.
Privacy policy: https://rahafv122-glitch.github.io/my-tasks/privacy.html

## What the iOS app adds

- Deadline reminders (local notifications): the evening before at 8 PM, and on the day at the task's time (9 AM if no time). Toggle with **Reminders**.
- A second copy of the tasks in native storage, so iOS can't clear them.
- App icon, branded launch screen (نوتة / Nota), privacy manifest, iPhone only.

## Optional account and sync

Off until `SYNC_URL` and `SYNC_KEY` are set in `index.html`. Then a **Sign in** button appears with:

- Email + password (sign up, sign in, password reset), or Apple, Google or Microsoft sign-in (Supabase Auth, PKCE).
- Sync between devices: one JSON row per user in `task_sync`, newest edit per task wins, deletes are kept as tombstones.
- Read-only import of the next 90 days of Google Calendar + Google Tasks, or Outlook Calendar + Microsoft To Do.
- In-app account deletion (`delete_my_account` RPC), as Apple requires.

Backend setup: `supabase/setup.sql` and [docs/accounts-setup-ar.md](docs/accounts-setup-ar.md).

## Project layout

| Path | What it is |
| --- | --- |
| `index.html`, `privacy.html`, `manifest.json`, `sw.js`, icons | The web app, served as-is by GitHub Pages |
| `scripts/build-web.mjs` | Copies the web app into `www/` and adds Capacitor's script (app copy only) |
| `capacitor.config.json` | App id `io.github.rahafv122.tasks`, app name |
| `ios/` | The Xcode project (Swift Package Manager, no CocoaPods) |
| `assets/` | Icon source (`icon.svg`), 1024×1024 icon and splash images |
| `supabase/setup.sql` | Database table, row-level security and account deletion |
| `.github/workflows/ios-testflight.yml` | Builds on a GitHub Mac and uploads to TestFlight |

## Build (needs Node 24+)

```sh
npm install
npm run build          # web files -> www/
npx cap sync ios       # copy www/ into the iOS project
npx cap open ios       # open in Xcode (Mac only)
```

Regenerate icons after changing `assets/`: `npm run assets`.

## Publishing to the App Store

See [docs/app-store-ar.md](docs/app-store-ar.md) (Arabic, step by step). In short:

1. Join the Apple Developer Program ($99/year).
2. In App Store Connect, create the app with bundle ID `io.github.rahafv122.tasks`.
3. Build and upload, either from a Mac with Xcode (Product > Archive > Distribute) or with no Mac
   by running the **iOS build to TestFlight** workflow after adding its four secrets.
4. Fill in the listing (screenshots, description, privacy URL, "Data Not Collected"), pick the build, submit for review.
