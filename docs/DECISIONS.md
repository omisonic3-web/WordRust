# Technical decisions

## Product scope

- Android first; offline-first document handling.
- WordRust owns branding, Romanian localization and product-specific UI.
- The pinned WordCraft Android project is the selected document engine and Android baseline.

## Engine integration

Use `vendor/wordcraft-android` as a Git submodule pinned to a reviewed commit. Do not copy upstream source into WordRust or track a moving branch. This keeps provenance clear and makes engine updates reviewable.

The upstream Android crate exposes its Rust engine through UniFFI. Do not introduce a second JNI bridge unless a measured technical requirement justifies it.

## Toolchain

Follow the pinned upstream build configuration. At the selected revision it specifies Gradle 9.5.1, Rust 1.99.0, Android API 29 minimum, AGP 9.2.1, Kotlin 2.3.21 and Compose BOM 2026.09.00. These versions are not assumed compatible with older WordRust/LumenStudio build settings; validate the upstream baseline first.

## Licensing

WordRust-specific code remains MIT licensed. WordCraft is MIT OR Apache-2.0. Keep upstream licence files, NOTICE, ATTRIBUTION and third-party font/icon licences intact. Any new assets must have documented redistribution rights.

## Compatibility policy

Do not infer supported formats from crate names alone. WordRust compatibility is defined by app-level tests and a regression corpus. Tests must cover read/write round trips and preservation of content the UI does not edit.
