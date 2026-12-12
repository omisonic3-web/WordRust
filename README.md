# WordRust

WordRust is an Android document editor built on the Rust-based WordCraft document engine, with a WordRust-branded Kotlin/Jetpack Compose experience.

## Project status

**The WordRust-branded Android debug APK builds successfully in GitHub Actions for ARM64 and x86_64.** The `feature/wordrust-editor-ro-ui` branch applies a Romanian overlay covering 24 start-screen texts and 115 editor labels. This is a partial localization: dialogs and other editor surfaces may still contain English, and the visual identity remains an initial branding pass.

The Android `testDebugUnitTest` task and `assembleDebug` both passed in workflow run [48956527058](https://github.com/omisonic3-web/WordRust/actions/runs/48956527058). A successful CI build does not establish feature correctness or production readiness. The app still requires device testing and WordRust-specific document regression tests.

**Romanian proofing is not available in the pinned engine yet.** The interface can be localized independently, but spell-checking and hyphenation for Romanian require engine work. See [Romanian proofing gap analysis](docs/ROMANIAN_PROOFING.md).

## Get the source

Clone the repository and its pinned engine:

```bash
git clone --recurse-submodules https://github.com/omisonic3-web/WordRust.git
```

For an existing clone:

```bash
git submodule update --init --recursive
```

## Apply WordRust identity (Windows)

From PowerShell in the repository root:

```powershell
.\scripts\prepare-wordrust.ps1
```

This applies the WordRust app label, Romanian “Open with” label, Romanian start-screen translations, Gradle project name and install ID `ro.wordrust.app`. Debug builds use `ro.wordrust.app.debug`. The internal Kotlin namespace remains upstream-compatible for this first pass. Python 3 is required for the UI localization overlay. Details: [WordRust branding overlay](docs/WORDRUST_BRANDING.md).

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

After applying the branding overlay and installing the prerequisites in [the Windows build guide](docs/WINDOWS_BUILD.md), run:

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
- **Compatibility:** retain upstream notices and all third-party asset/font licences.

## Development principles

1. Keep the upstream engine pinned and review updates before adopting them.
2. Preserve copyright, licence and attribution notices.
3. Do not silently discard unsupported document content.
4. Keep document operations off the UI thread.
5. Add Romanian proofing and localization without removing upstream language support.
6. Do not claim Word compatibility until WordRust-specific regression tests pass.

## Milestones

1. [x] Initialize WordRust repository and architecture.
2. [x] Pin WordCraft Android as a Git submodule.
3. [x] Add repeatable WordRust application identity overlay.
4. [x] Produce the first branded Android debug APK in GitHub Actions (ARM64 + x86_64).
5. [x] Pass Android unit tests in CI. [ ] Validate on physical Android devices.
6. [ ] Apply final WordRust icon, visual theme and full Romanian UI.
7. [ ] Implement Romanian proofing and validate diacritics.
8. [ ] Add WordRust-specific DOCX import/export regression fixtures.
9. [ ] Verify save, reopen, formatting, tables, images and PDF export on device.
10. [ ] Add signed release build and release instructions.

## Licensing

WordRust-specific files in this repository are MIT licensed. The integrated WordCraft source is separately licensed MIT OR Apache-2.0. Third-party assets and fonts retain their own licences. See [the integration notes](docs/WORDCRAFT_INTEGRATION.md), the upstream `NOTICE`, `ATTRIBUTION.md`, `LICENSE-MIT` and `LICENSE-APACHE`.
