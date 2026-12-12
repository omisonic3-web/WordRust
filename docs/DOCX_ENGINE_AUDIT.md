# DOCX engine audit (pinned WordCraft revision)

Audited upstream revision: `b2b7cf913c6f61604062e2db30962f32ec921b11`.

This is a source-level audit of existing upstream test coverage. It is not a claim that WordRust has passed end-to-end DOCX compatibility tests on Android.

## Existing upstream coverage found

The pinned engine already has a substantial DOCX test suite under `vendor/wordcraft-android/crates/docx/tests/`:

- `roundtrip.rs`: programmatically builds documents, writes DOCX, reads it back and asserts character/paragraph properties, styles, numbering, tables and additional document features.
- `passthrough.rs`: verifies preservation of package parts WordCraft does not model, including relationships and content-type declarations.
- `fixtures.rs`: shared helpers and fixture support.
- `word_xml.rs`: Flat OPC and Word 2003 XML import tests, including text, formatting, hyperlinks, images, tables and metadata.
- Additional focused suites cover malformed input, bidi, comments/citations, content controls, custom XML, privacy, settings merge, text boxes, sections and other OOXML features.

These tests are useful engine regression coverage. They do not replace WordRust-specific tests using actual Romanian DOCX fixtures and the Android Storage Access Framework.

## WordRust-specific gaps

1. No checked-in Romanian DOCX fixture set has been added yet.
2. No dedicated assertion has been added for preserving Romanian `w:lang="ro-RO"` across a save/reopen cycle.
3. No WordRust integration test exercises the user-facing Android open → edit → save-as → reopen flow.
4. No physical-device verification has been recorded for SAF permissions, provider cancellation, sharing or large documents.
5. Existing upstream tests are primarily model/package round trips and hand-written specification samples; they are not a compatibility certification against Microsoft Word.

## Next implementation sequence

1. Add minimal, redistributable Romanian DOCX fixtures (or generate deterministic packages in Rust tests).
2. Cover all five Romanian diacritics in both cases and mixed Romanian/English runs.
3. Add language-tag tests for `w:lang` on run and paragraph properties, then save and reopen the package.
4. Reuse upstream round-trip and passthrough test patterns for tables, images, relationships and unknown OOXML parts.
5. Add Android instrumentation coverage for SAF open/save/share, then run on API 29 and a current Android release.
6. Keep unsupported OOXML parts preservation as a release gate; do not silently discard content.

## Result

The source audit confirms that the upstream engine has broad existing DOCX round-trip and passthrough tests. The WordRust-specific Romanian fixture and Android end-to-end coverage remains outstanding. The correct next step is to extend the pinned engine tests through the reproducible WordRust overlay rather than duplicate all upstream tests.
