# DOCX compatibility regression plan

This document defines the WordRust-specific validation gate for DOCX import, editing and export. It is a test plan, not a claim that these cases already pass.

## Test fixture set

Keep fixtures small, deterministic and legally redistributable. Generate them in tests where practical; store source inputs and expected semantic assertions alongside each fixture.

| Fixture | Required content |
|---|---|
| ro-basic.docx | Romanian paragraphs containing ă, â, î, ș, ț in lower- and uppercase; punctuation; blank paragraphs |
| ro-runs.docx | Bold, italic, underline, strike-through, font family/size/color, mixed Romanian and English runs |
| ro-paragraphs.docx | Alignment, indentation, spacing, keep-with-next, page breaks |
| ro-lists.docx | Numbered and bulleted lists, nested levels, restart numbering |
| ro-tables.docx | Tables with merged cells, widths, borders, shading, vertical alignment and diacritics |
| ro-images.docx | Inline and anchored images, alt text, image relationships and captions |
| ro-sections.docx | Multiple sections, page size/orientation, margins, headers, footers and page numbering |
| unknown-ooxml.docx | Custom XML, content controls, comments, bookmarks, hyperlinks and an unknown extension part to test preservation |

## Required test sequence

1. Open the original DOCX and assert that it is recognized as a DOCX package.
2. Assert key semantic content, relationships and document metadata are available to the document model.
3. Make a deterministic edit to a paragraph without touching unrelated content.
4. Save to a new DOCX file.
5. Reopen the saved file in a fresh document instance.
6. Assert edited text and all supported formatting are retained.
7. Compare package relationships and unsupported OOXML parts against the original. Any unsupported part that cannot be preserved must be reported explicitly; it must not be silently discarded.
8. Verify Romanian text byte-for-byte after UTF-8 decoding and confirm w:lang="ro-RO" remains attached to the appropriate runs.

## Android workflow checks

- Open from Android Storage Access Framework using a local provider.
- Save to a new destination using the create-document flow.
- Handle cancellation, read-only documents, permission revocation and insufficient storage.
- Share the exported DOCX to another app and reopen the shared copy.
- Confirm large-document operations do not block the main thread.
- Repeat on the minimum supported Android version and a current Android version.

## Release gate

- All fixture tests pass on the pinned engine revision.
- No silent loss of text, images, tables, relationships, metadata or unknown package parts.
- DOCX files reopen in WordRust after export and in at least one independent DOCX reader.
- Android open/save/share flows pass on a physical device.
- Any unsupported feature is documented in the UI or compatibility notes.

## Current status

The upstream WordCraft engine is integrated as a pinned submodule. Two deterministic WordRust-specific DOCX round-trip regressions are injected into the pinned engine test suite during CI: (1) Romanian upper/lowercase diacritics and separate `ro-RO` / `en-US` run language tags in a paragraph; (2) Romanian text and `ro-RO` metadata inside a table cell, together with an embedded PNG and its alt text/media bytes. Both tests passed in Android CI run [48998039456](https://github.com/omisonic3-web/WordRust/actions/runs/48998039456). This is focused generated-model coverage, not a complete set of real-world DOCX fixtures. Sections, headers/footers, complex lists, unknown OOXML package parts, Android SAF flows and physical-device tests remain outstanding.
