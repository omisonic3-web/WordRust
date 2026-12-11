# Technical decisions

## Initial scope
- Target Android first; keep the core host-testable.
- Initial document interchange target is DOCX (Office Open XML). Do not promise legacy DOC support in the first release.
- PDF creation starts with Android's print/PDF pipeline unless a later requirement justifies a dedicated renderer.

## DOCX library selection
No third-party DOCX crate has been selected yet. Before adoption, evaluate:
1. Android NDK target support and dependency tree.
2. Ability to preserve unknown OOXML ZIP entries and relationships.
3. Read/write coverage for styles, numbering, tables, drawings and sections.
4. License compatibility and maintenance activity.
5. Round-trip results against a checked-in fixture corpus.

A parser that extracts text is not sufficient for an editable Word-compatible application.
