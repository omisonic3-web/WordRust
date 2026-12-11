# Architecture

## Product boundary

WordRust owns its Android identity, Romanian localization, app-level settings, onboarding and future product-specific UI. The pinned WordCraft submodule supplies the Android application baseline and Rust document engine.

Upstream source:
- `vendor/wordcraft-android`
- Android Gradle project: `vendor/wordcraft-android/apps/wordcraft-android/android`
- Rust Android crate: `vendor/wordcraft-android/apps/wordcraft-android`

See [WORDCRAFT_INTEGRATION.md](WORDCRAFT_INTEGRATION.md) for the exact pinned revision and licence rules.

## Engine and platform boundary

The upstream Rust engine owns document model operations, file-format handling, layout, rendering, fonts, PDF and proofing. Its Android crate exposes the engine to Kotlin using UniFFI. Android owns lifecycle, Storage Access Framework, permissions, platform pickers, sharing and printing.

Keep expensive document operations off the main thread. Do not pass Android framework objects into Rust; use the upstream binding API and URI/file adapter.

## WordRust layer

WordRust-specific work should be isolated from the upstream engine wherever possible:
- app name, icon, package identity and visual theme;
- Romanian UI strings and locale-aware formatting;
- Romanian proofing dictionaries/hyphenation where supported by the engine;
- product defaults and onboarding;
- WordRust regression fixtures and device tests.

Avoid editing upstream engine files directly unless a required bug fix is contributed upstream or documented as a maintained patch.

## Format compatibility

The pinned engine contains separate crates for DOCX, legacy DOC, PDF, document layout and other formats. Actual WordRust support must be defined by tested workflows, not by the existence of a parser crate.

Regression tests must cover text, formatting, tables, images, sections, headers/footers, relationships and unknown OOXML package parts. A successful open/save cycle must not silently lose content.

## Toolchain

The pinned Android baseline currently specifies Gradle 9.5.1, AGP 9.2.1, Kotlin 2.3.21, Android API 29 minimum, Rust 1.99.0 and an Android NDK build through cargo-ndk. Follow the versions and build scripts in the pinned submodule rather than copying older toolchain versions from the initial WordRust prototype.
