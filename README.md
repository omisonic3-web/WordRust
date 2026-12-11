# WordRust

WordRust is an Android document editor built on the Rust-based WordCraft document engine, with a WordRust-branded Kotlin/Jetpack Compose experience.

## Project status

**Pinned engine integrated; repeatable WordRust application identity overlay added; Android build and device validation still required.** The upstream WordCraft Android project is pinned as a Git submodule. This gives WordRust a real document engine and Android application baseline instead of maintaining an incomplete parallel DOCX implementation.

No feature is considered verified in WordRust until the pinned app is built, tested, and its behavior checked under the WordRust identity.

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

This applies the WordRust app label, Romanian “Open with” label, Gradle project name and install ID `ro.wordrust.app`. Debug builds use `ro.wordrust.app.debug`. The internal Kotlin namespace remains upstream-compatible for this first pass. Details: [WordRust branding overlay](docs/WORDRUST_BRANDING.md).

## Android baseline

Open this directory in Android Studio:

`vendor/wordcraft-android/apps/wordcraft-android/android`

The pinned upstream Android project currently uses:
- Gradle 9.5.1 and Android Gradle Plugin 9.2.1.
- Kotlin 2.3.21 and Jetpack Compose (Compose BOM 2026.09.00).
- Rust native library exposed to Kotlin through UniFFI.
- Rust 1.99.0 toolchain (the workspace declares a 1.95 minimum).
- Android API 29 minimum (Android 10).
- Android NDK and `cargo-ndk` for native ABI builds.

Use the Gradle wrapper and toolchain requirements in the pinned upstream revision. The first validation target is an ARM64 Android build. The x86_64 ABI is used for emulators.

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
4. [ ] Build and validate the branded Android baseline.
5. [ ] Apply final WordRust icon, visual theme and full Romanian UI.
6. [ ] Implement Romanian proofing and validate diacritics.
7. [ ] Add WordRust-specific DOCX import/export regression fixtures.
8. [ ] Verify save, reopen, formatting, tables, images and PDF export on device.
9. [ ] Add CI and release instructions for Android Studio.

## Licensing

WordRust-specific files in this repository are MIT licensed. The integrated WordCraft source is separately licensed MIT OR Apache-2.0. Third-party assets and fonts retain their own licences. See [the integration notes](docs/WORDCRAFT_INTEGRATION.md), the upstream `NOTICE`, `ATTRIBUTION.md`, `LICENSE-MIT` and `LICENSE-APACHE`.
