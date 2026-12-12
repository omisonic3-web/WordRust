# Roadmap

## Foundation

- [x] Create WordRust repository and initial documentation.
- [x] Add Rust workspace prototype and basic model tests.
- [x] Pin WordCraft Android source as a Git submodule.
- [x] Record upstream revision and licence/attribution requirements.
- [x] Clone with submodules and verify the Android Gradle build in GitHub Actions.
- [x] Verify native Rust build and Android packaging for arm64-v8a and x86_64.
- [x] Run Android unit tests in CI (`testDebugUnitTest`).

## WordRust product layer

- [x] Add repeatable WordRust app identity overlay (application ID and app labels).
- [ ] Apply final WordRust launcher icon and brand assets.
- [ ] Establish WordRust theme and accessible light/dark palettes.
- [x] Add first Romanian start-screen translation overlay (24 texts).
- [x] Add first Romanian editor palette/command label overlay (115 labels); full UI localization remains open.
- [ ] Complete Romanian localization of dialogs, menus, accessibility strings and settings.
- [x] Integrate Romanian Hunspell spell-checking in the reproducible engine overlay.
- [x] Bundle the MPL-licensed Romanian dictionary as offline Android assets and copy it to app-private storage at startup.
- [x] Disable English hyphenation fallback for Romanian until native Romanian patterns are available.
- [ ] Implement Romanian ranked spelling suggestions.
- [ ] Implement Romanian grammar checks with tested Romanian rules.
- [ ] Add Romanian hyphenation patterns only after source/licence review and tests.
- [ ] Review file picker, save-as, autosave, share and print flows under WordRust branding.

## Compatibility and quality

- [x] Add Romanian Hunspell parser, dictionary discovery, diacritics, missing-dictionary and hyphenation regression tests (210 proofing tests passed in Android CI).
- [ ] Verify dictionary installation on first launch, app upgrade and offline startup on physical Android devices.
- [x] Audit the pinned upstream DOCX round-trip and package-part passthrough test suites; document existing coverage and WordRust-specific gaps (`docs/DOCX_ENGINE_AUDIT.md`).
- [x] Add generated WordRust DOCX round-trip tests for Romanian paragraph/table text, `ro-RO` language metadata, and embedded PNG media (CI run 48998039456).
- [ ] Expand coverage with real-world Romanian DOCX fixtures, sections, headers/footers and unknown OOXML parts.
- [ ] Test open-edit-save-reopen for paragraphs, character formatting and paragraph formatting.
- [ ] Test lists, tables, images, sections, headers and footers.
- [ ] Test PDF export/print and document sharing.
- [ ] Verify preservation of unsupported OOXML parts and relationships.
- [ ] Add WordRust-specific Rust/Kotlin tests and Android instrumentation coverage.
- [ ] Test on a physical Android device and document release signing.

## Release gate

A milestone is complete only when its automated tests pass and its behavior is verified on an Android device or emulator. The Android workflow run [48998039456](https://github.com/omisonic3-web/WordRust/actions/runs/48998039456) passed the Romanian DOCX paragraph/table/image regression tests, all 210 patched proofing crate tests, Android unit tests and debug APK compilation for ARM64 and x86_64. This does not yet establish physical-device behavior, Android SAF correctness, or broad compatibility with external DOCX files.

See [Romanian proofing](ROMANIAN_PROOFING.md) for implementation details, tests and remaining limitations.
