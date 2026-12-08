# Rahaf's Tasks

A personal task and deadline list. It runs two ways from the same `index.html`:

- **Web app (PWA)** on GitHub Pages: https://rahafv122-glitch.github.io/my-tasks/
- **iOS app** for the App Store, wrapped with [Capacitor](https://capacitorjs.com) in `ios/`.

Tasks are saved only on the device. Use **Backup** to get a restore link and **Restore** to paste one back.
Privacy policy: https://rahafv122-glitch.github.io/my-tasks/privacy.html

## What the iOS app adds

- Deadline reminders (local notifications): the evening before at 8 PM, and on the day at the task's time (9 AM if no time). Toggle with **Reminders**.
- A second copy of the tasks in native storage, so iOS can't clear them.
- App icon, light and dark launch screens, privacy manifest, iPhone only.

## Project layout

| Path | What it is |
| --- | --- |
| `index.html`, `privacy.html`, `manifest.json`, `sw.js`, icons | The web app, served as-is by GitHub Pages |
| `scripts/build-web.mjs` | Copies the web app into `www/` and adds Capacitor's script (app copy only) |
| `capacitor.config.json` | App id `io.github.rahafv122.tasks`, app name |
| `ios/` | The Xcode project (Swift Package Manager, no CocoaPods) |
| `assets/` + `scripts/make-icon.py` | Source icon (1024×1024) and splash images |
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
