# WordRust

Native Android document editor with a Rust document core and a Kotlin/Jetpack Compose UI.

## Project status

**Foundation phase.** The repository is being initialized. Features are added in small, testable milestones; no DOCX capability is considered complete until round-trip tests pass.

## Architecture

- **Android app:** Kotlin, Jetpack Compose, Material 3, Android Storage Access Framework.
- **Document core:** Rust library exposed to Android through JNI (UniFFI/JNI boundary to be selected after a minimal device build).
- **Document model:** structured paragraphs, runs, styles, lists, tables and page settings.
- **File formats:** DOCX import/export first; plain text next; PDF export through Android printing initially.
- **Offline-first:** documents remain on-device unless the user explicitly exports or shares them.

## Development principles

1. Preserve existing DOCX content that the editor does not understand.
2. Never silently discard formatting or unsupported OOXML parts.
3. Keep editing and file I/O responsive; parsing and export run off the UI thread.
4. Test Rust independently and verify Android ARM64 packaging in CI.
5. Avoid claiming Microsoft Word parity until compatibility is demonstrated.

## Planned milestones

1. Repository and Android/Rust build foundation.
2. DOCX package inspection and safe read/write round-trip.
3. Native editor with selection, cursor, undo/redo and autosave.
4. Character/paragraph formatting, lists and styles.
5. Tables, images, headers/footers and page layout.
6. DOCX import/export hardening, PDF export and accessibility.
7. Device testing, performance and release signing instructions.

## Build

The Android project will document the exact JDK, Android SDK, NDK and Rust targets once the initial Gradle/NDK build is wired up.
