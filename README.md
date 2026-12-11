# WordRust

WordRust is an Android document editor built on the Rust-based WordCraft document engine, with a WordRust-branded Kotlin/Jetpack Compose experience planned on top.

## Project status

**Engine source integrated; Android rebranding and validation in progress.** The upstream WordCraft Android project is pinned as a Git submodule. This gives WordRust a real document engine and Android application baseline instead of maintaining an incomplete parallel DOCX implementation.

No feature is considered verified in WordRust until the pinned upstream app is built, tested, and the behavior is checked under the WordRust identity.

## Get the source

Clone the repository and its pinned engine:

```bash
git clone --recurse-submodules https://github.com/omisonic3-web/WordRust.git
```

For an existing clone:

```bash
git submodule update --init --recursive
```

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

## Architecture direction

- **Android UI:** Kotlin, Jetpack Compose, Material 3; WordRust branding and Romanian localization will live in this repository.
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
3. [ ] Build and validate the pinned Android baseline.
4. [ ] Apply WordRust app identity, icon, colors and Romanian UI.
5. [ ] Add Romanian proofing resources and verify diacritics.
6. [ ] Add WordRust-specific DOCX import/export regression fixtures.
7. [ ] Verify save, reopen, formatting, tables, images and PDF export on device.
8. [ ] Add CI and release instructions for Android Studio.

## Licensing

WordRust-specific files in this repository are MIT licensed. The integrated WordCraft source is separately licensed MIT OR Apache-2.0. Third-party assets and fonts retain their own licences. See [the integration notes](docs/WORDCRAFT_INTEGRATION.md), the upstream `NOTICE`, `ATTRIBUTION.md`, `LICENSE-MIT` and `LICENSE-APACHE`.
