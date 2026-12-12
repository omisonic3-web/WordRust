# WordRust

WordRust is an Android document editor built on the Rust-based WordCraft document engine, with a WordRust-branded Kotlin/Jetpack Compose experience.

## Project status

**A WordRust debug APK builds successfully in GitHub Actions for ARM64 and x86_64.** The current `feature/wordrust-editor-ro-ui` branch applies a Romanian overlay covering 24 start-screen texts and 115 editor labels. This remains partial localization: dialogs and other editor surfaces may still contain English.

**Romanian spell-checking is now integrated in the WordRust build overlay.** It uses the licensed Hunspell `ro_RO` dictionary offline, recognizes `ro`, `ro-RO`, `ro_RO` and `ron`, and avoids applying English hyphenation to Romanian. The implementation is applied reproducibly to the pinned WordCraft submodule during local preparation and Android CI. Romanian grammar checking and ranked spelling suggestions are not implemented yet.

The Android workflow [48982440675](https://github.com/omisonic3-web/WordRust/actions/runs/48982440675) passed all 210 proofing crate tests (including the Romanian tests), Android `testDebugUnitTest`, and `assembleDebug`; the APK artifact was uploaded. This is CI verification, not physical-device validation. DOCX round-trip tests and device testing remain open.

## Get the source

Clone the repository and its pinned engine:

```bash
git clone --recurse-submodules https://github.com/omisonic3-web/WordRust.git
```

For an existing clone:

```bash
git submodule update --init --recursive
```

## Apply WordRust identity and Romanian overlays (Windows)

From PowerShell in the repository root:

```powershell
.\scripts\prepare-wordrust.ps1
```

This applies the WordRust app label, Romanian “Open with” label, Romanian start-screen translations, Gradle project name, install ID `ro.wordrust.app`, and Romanian Hunspell proofing integration. Debug builds use `ro.wordrust.app.debug`. The internal Kotlin namespace remains upstream-compatible for this first pass. Python 3 is required. Details: [WordRust branding overlay](docs/WORDRUST_BRANDING.md) and [Romanian proofing](docs/ROMANIAN_PROOFING.md).

## Android baseline

Open this directory in Android Studio:

`vendor/wordcraft-android/apps/wordcraft-android/android`

The pinned upstream Android project currently uses:
- Gradle 9.5.1 and Android Gradle Plugin 9.2.1.
- Kotlin 2.3.21 and Jetpack Compose (Compose BOM 2026.09.00) upstream; the WordRust build overlay pins Kotlin 2.4.20 and Compose BOM 2026.06.00 for compileSdk 36.
- Rust native library exposed to Kotlin through UniFFI.
- Rust 1.99.0 toolchain (the workspace declares a 1.95 minimum).
- Android API 29 minimum (Android 10).
- Android NDK and `cargo-ndk` for native ABI builds.

Use the Gradle wrapper and toolchain requirements in the pinned upstream revision. The CI debug build targets ARM64 and x86_64.

### Windows debug build

After applying the branding/proofing overlays and installing the prerequisites in [the Windows build guide](docs/WINDOWS_BUILD.md), run:

```powershell
cd vendor/wordcraft-android/apps/wordcraft-android/android
.\gradlew.bat assembleDebug "-Pwordcraft.abis=arm64-v8a" --no-daemon
```

APK: `app/build/outputs/apk/debug/app-debug.apk`.

## Architecture direction

- **Android UI:** Kotlin, Jetpack Compose, Material 3; WordRust branding and Romanian localization live in this repository's overlay.
- **Document engine:** pinned WordCraft Rust workspace, including document model, DOCX, layout, rendering, fonts, PDF and proofing crates.
- **Rust/Kotlin boundary:** UniFFI as implemented by upstream.
- **Storage:** Android Storage Access Framework; offline-first, user-controlled files.
- **Romanian proofing:** WordRust-maintained reproducible overlay on the pinned engine; dictionary files and licences are preserved in `assets/romanian-hunspell/`.
- **Compatibility:** retain upstream notices and all third-party asset/font licences.

## Development principles

1. Keep the upstream engine pinned and review updates before adopting them.
2. Preserve copyright, licence and attribution notices.
3. Do not silently discard unsupported document content.
4. Keep document operations off the UI thread.
5. Keep Romanian proofing, localization and dictionary data reproducible in this repository.
6. Do not claim Word compatibility until WordRust-specific regression tests pass.

## Milestones

1. [x] Initialize WordRust repository and architecture.
2. [x] Pin WordCraft Android as a Git submodule.
3. [x] Add repeatable WordRust application identity overlay.
4. [x] Produce the first branded Android debug APK in GitHub Actions (ARM64 + x86_64).
5. [x] Pass Android unit tests in CI. [ ] Validate on physical Android devices.
6. [ ] Apply final WordRust icon, visual theme and full Romanian UI.
7. [x] Integrate offline Romanian Hunspell spell-checking and automated engine tests. [ ] Verify first-install/upgrade behavior on device.
8. [ ] Add WordRust-specific DOCX import/export regression fixtures.
9. [ ] Verify save, reopen, formatting, tables, images and PDF export on device.
10. [ ] Add Romanian suggestions, grammar checks and Romanian hyphenation only with separately tested rules.
11. [ ] Add signed release build and release instructions.

## Licensing

WordRust-specific files in this repository are MIT licensed. The integrated WordCraft source is separately licensed MIT OR Apache-2.0. Romanian Hunspell data is separately licensed under the selected MPL 1.1 option with notices included. Third-party assets and fonts retain their own licences. See [the integration notes](docs/WORDCRAFT_INTEGRATION.md), the upstream `NOTICE`, `ATTRIBUTION.md`, `LICENSE-MIT` and `LICENSE-APACHE`.
