# Roadmap

- [x] Create repository and document architecture.
- [ ] Add reproducible Android Gradle project and Rust workspace.
- [ ] Add Rust document model and unit tests.
- [ ] Evaluate DOCX libraries with Android-target compatibility, license and round-trip fixtures.
- [ ] Implement safe DOCX open/save without dropping unknown package parts.
- [ ] Build Compose editor shell and document list.
- [ ] Implement cursor, selection, editing, undo/redo and autosave.
- [ ] Implement character and paragraph formatting.
- [ ] Implement lists, styles and tables.
- [ ] Implement image insertion and page layout.
- [ ] Add PDF export/print and share flows.
- [ ] Add CI for Rust tests and Android ARM64 debug APK.
- [ ] Test on physical devices and publish release instructions.

## Release gate
A milestone is complete only when automated tests pass and the behavior is verified on an Android device/emulator. DOCX round-trip tests must include text, formatting, tables, images and unsupported/unknown package parts.
