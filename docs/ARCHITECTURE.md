# Architecture

## Boundary
The Android app owns lifecycle, UI state, document picker, permissions, autosave scheduling and platform export/print. The Rust library owns deterministic document-model operations and, once selected and validated, DOCX package parsing/writing.

The boundary must exchange versioned, plain data structures. Do not pass Android framework objects into Rust.

## Document model (first iteration)
- Document: ordered blocks and document metadata.
- Paragraph: ordered text runs and paragraph properties.
- Text run: text plus character properties.
- Properties: optional values so inherited/default formatting is distinguishable from explicit formatting.
- Unknown DOCX package parts: preserve unchanged whenever feasible.

## DOCX safety
DOCX is an OOXML ZIP package, not a single text file. Import/export must preserve relationships, media, styles, numbering, headers, footers and unknown parts. Early milestones must not rewrite a package using a lossy text-only representation.

## Android integration
Use Kotlin coroutines for background work. Keep UI rendering independent of the Rust implementation so the core can be tested on a desktop host and Android ARM64.

## Compatibility policy
Start with common .docx documents. Legacy binary .doc is a separate format and is not promised in the initial release. Macro-enabled .docm is out of scope initially.
