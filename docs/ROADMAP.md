# Roadmap

## Foundation

- [x] Create WordRust repository and initial documentation.
- [x] Add Rust workspace prototype and basic model tests.
- [x] Pin WordCraft Android source as a Git submodule.
- [x] Record upstream revision and licence/attribution requirements.
- [ ] Clone with submodules and verify the upstream Android Gradle build.
- [ ] Verify native Rust build for arm64-v8a and x86_64.

## WordRust product layer

- [x] Add repeatable WordRust app identity overlay (application ID and app labels).
- [ ] Apply final WordRust launcher icon and brand assets.
- [ ] Establish WordRust theme and accessible light/dark palettes.
- [ ] Localize app UI into Romanian.
- [ ] Add Romanian spelling and hyphenation to the engine (not present in pinned upstream).
- [ ] Add Romanian grammar checks only when implemented and tested.
- [ ] Review file picker, save-as, autosave, share and print flows under WordRust branding.

## Compatibility and quality

- [ ] Create DOCX regression fixtures with Romanian text and diacritics.
- [ ] Test open-edit-save-reopen for paragraphs, character formatting and paragraph formatting.
- [ ] Test lists, tables, images, sections, headers and footers.
- [ ] Test PDF export/print and document sharing.
- [ ] Verify preservation of unsupported OOXML parts and relationships.
- [ ] Add WordRust-specific Rust/Kotlin tests and Android CI.
- [ ] Test on a physical Android device and document release signing.

## Release gate

A milestone is complete only when its automated tests pass and its behavior is verified on an Android device or emulator. Upstream feature presence alone does not count as WordRust validation.

See [Romanian proofing gap analysis](ROMANIAN_PROOFING.md) for the confirmed engine limitation and implementation plan.
