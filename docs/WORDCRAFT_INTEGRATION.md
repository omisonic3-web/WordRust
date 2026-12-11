# WordCraft Android integration

## Upstream

WordRust tracks the upstream project as a Git submodule:

- Repository: https://github.com/bearcraft-studios/wordcraft-android
- Pinned revision: `b2b7cf913c6f61604062e2db30962f32ec921b11`
- Upstream licence: MIT OR Apache-2.0 (see upstream `LICENSE-MIT` and `LICENSE-APACHE`).
- Third-party assets and fonts retain their own licences and notices; see upstream `NOTICE` and `ATTRIBUTION.md`.

The submodule is pinned to a commit rather than a moving branch so builds are reproducible and upstream changes are reviewed before adoption.

## Why this engine

The upstream Android crate exposes the WordCraft Rust engine to Kotlin using UniFFI. Its workspace separates document model, DOCX, layout, rendering, fonts, PDF and proofing. This is a stronger starting point than maintaining a second document engine in WordRust.

## Checkout

Clone with submodules:

```bash
git clone --recurse-submodules https://github.com/omisonic3-web/WordRust.git
```

If the repository was already cloned:

```bash
git submodule update --init --recursive
```

The Android Gradle project currently lives at:

`vendor/wordcraft-android/apps/wordcraft-android/android`

Open that directory in Android Studio for an upstream baseline build. The root WordRust Android shell and branding will be layered on after validating this pinned baseline.

## Integration rules

1. Keep the upstream source as a submodule; do not copy it or remove its copyright notices.
2. Keep WordRust-specific UI, Romanian localization, app identity and settings in this repository.
3. Review upstream commits and license/asset changes before updating the pinned revision.
4. Do not claim a format feature is supported by WordRust until it is exercised in WordRust's own Android build and regression tests.
5. The upstream project requires Rust 1.95 and Android API 29 (Android 10) in its current Android Gradle configuration. Use the toolchain versions declared by the pinned upstream revision.

## Current status

The upstream engine is now pinned in this repository. This is source integration, not yet a completed WordRust-branded application. A reproducible Android build, Romanian proofing resources, UI rebranding and WordRust-specific regression tests remain to be completed.
