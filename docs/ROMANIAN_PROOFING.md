# Romanian proofing gap analysis

## Finding

The pinned WordCraft revision `b2b7cf913c6f61604062e2db30962f32ec921b11` does not currently expose Romanian as a proofing language.

In `crates/proof/src/lang.rs`, `ProofLang` has English, Polish, Bulgarian, Portuguese, Italian, Croatian, Turkish, Russian, Czech and `Other`, but no Romanian variant. `ProofLang::from_tag` therefore resolves `ro`, `ro-RO` and `ron` to `Other`. That means Romanian spelling and grammar marks are not provided by this proofing layer. This is an engine capability gap, not just a missing Android translation.

## WordRust implementation plan

1. Add a Romanian proofing variant and resolve BCP 47 tags `ro`, `ro-RO` and ISO 639-2 alias `ron`.
2. Integrate a Romanian Hunspell dictionary (`ro_RO`) only after verifying its source, licence, redistribution terms and attribution.
3. Add Romanian hyphenation patterns with their own licence and attribution review.
4. Add Romanian grammar checks incrementally; do not claim grammar checking merely because spell-check is available.
5. Add unit tests for tag resolution, dictionary loading, suggestions, Romanian diacritics (ă, â, î, ș, ț), hyphenation and false positives.
6. Add DOCX fixtures whose `w:lang` is `ro-RO`, then test open-edit-save-reopen and preservation of language metadata.
7. Expose a Romanian proofing preference in the WordRust UI only after the engine path is implemented and tested.

## Scope and safety

Do not edit the pinned submodule in place as an undocumented local change. Implement Romanian proofing in a reviewed WordRust engine fork or a maintained patch series, keep upstream notices intact, and pin the resulting engine revision. Until those tests pass, WordRust must clearly treat Romanian proofing as not yet available.

## Current status

- [x] Confirmed Romanian is absent from the pinned `ProofLang` enum and tag resolver.
- [ ] Select and licence-review Romanian dictionary and hyphenation data.
- [ ] Implement Romanian engine support.
- [ ] Add regression tests and validate on Android.


## Verified integration points in the pinned engine

The pinned engine already contains the reusable Hunspell loader needed for a Romanian dictionary:

- `crates/proof/src/hunspell.rs` reads UTF-8 `.aff`/`.dic` pairs, caps each file at 64 MiB, and searches a configured dictionary directory before system paths.
- `crates/proof/src/affix.rs` parses the Hunspell rules; a language module can use `AffixDict::from_hunspell` for explicitly installed dictionary text.
- Existing language modules (for example `crates/proof/src/pt/mod.rs` and `cs/mod.rs`) provide the reference lifecycle: lazy load, cached dictionary, reload, installed path, availability check, and quiet behavior when no dictionary exists.
- The central dispatch points are `set_dictionaries_folder`, `installed_dictionaries`, `missing_dictionary`, `check_spelling_in`, `is_correct_in_with`, `suggest_in`, and the language-specific grammar dispatch in `crates/proof/src/lib.rs`.

This narrows the engine work: Romanian does not need a new Hunspell parser. It needs a dedicated `ro` language module and complete registration in those central dispatch points, plus `ProofLang::Ro` and tag tests in `lang.rs`.

## Android-specific dictionary delivery

A desktop system Hunspell installation cannot be assumed on Android. The Android app must therefore ship the approved Romanian `.aff` and `.dic` files as app assets, copy them once into an app-private writable directory (for example `files/dictionaries`), and pass that directory to `set_dictionaries_folder` before proofing starts. The app must handle first-launch copy, app upgrade replacement, I/O errors, and dictionary version/attribution metadata. The dictionary must not be copied to shared storage or require a user to install LibreOffice.

The engine's existing directory search is suitable for this design, but the Android asset-copy/bootstrap path is not yet implemented or verified in WordRust. A desktop-only test that finds a dictionary on the developer machine is not sufficient.

## Required implementation and test sequence

1. Add `ProofLang::Ro`, recognize `ro`, `ro-RO`, `ro_RO`, and `ron`, and add tag/code/proofed-language tests.
2. Add `crates/proof/src/ro/mod.rs` using the existing Hunspell lifecycle. Keep grammar dispatch empty initially; do not attach English or generic rules and label them Romanian.
3. Register Romanian in dictionary folder reload, installed dictionary reporting, missing-dictionary status, spelling issue messages, correctness and suggestion dispatch.
4. Add Android asset packaging and private-directory bootstrap, then verify the exact path is configured before the first proofing request.
5. Add dictionary-backed tests for common Romanian words and inflections, deliberate misspellings, suggestions, case handling, hyphenated words, user dictionary behavior, missing dictionary behavior, and all five Romanian diacritics: `ă â î ș ț`.
6. Add Android instrumentation coverage for first install, upgrade, offline startup, and dictionary reload. Add DOCX coverage for `w:lang="ro-RO"` and mixed-language runs.
7. Only after these pass, expose Romanian as an available proofing language in settings. Keep grammar and hyphenation as separate future milestones.

## Current implementation boundary

The above is a source-verified integration design, not an implementation claim. The pinned submodule is a Git link in WordRust; editing its source through the ordinary WordRust file API would not change the pinned engine commit. The maintained implementation must therefore be delivered as a reproducible patch/overlay applied to the exact pinned revision (or as a separately maintained fork with a new pinned commit), and CI must compile and test that patched engine. Until that is done, Romanian spell-check remains unavailable.


## Romanian Hunspell data selected

WordRust now uses the Romanian Hunspell package, version 3.3.10, from the LibreOffice dictionaries repository. The source revision is pinned to `79195b017e6d70151337856c59e7d13d311d6630`; the original `ro_RO.aff` and `ro_RO.dic` blobs are preserved unchanged. The package is tri-licensed GPL 2.0 / LGPL 2.1 / MPL 1.1. WordRust elects the MPL 1.1 option for these dictionary data files and includes the complete `COPYING.MPL` text and upstream `README_EN.txt` attribution in `assets/romanian-hunspell`. See `assets/romanian-hunspell/NOTICE.md` for the pinned provenance and blob identifiers.

The proofing overlay now adds `ProofLang::Ro`, Romanian tag aliases, dictionary reload/reporting, the missing-dictionary identifier, Romanian spelling dispatch and a Romanian issue message. Grammar checks and ranked suggestions are deliberately not advertised yet.

The Android overlay copies the approved dictionary and notices into app assets. At first launch or after a dictionary-version change, `WordcraftApplication` copies the two Hunspell files into the app-private `files/dictionaries` folder and sets `WORDCRAFT_DICTIONARIES` before creating the Rust session. This keeps spell-check available offline and avoids requiring a system Hunspell installation or shared-storage permission.

The regression suite includes a parser/word-recognition test against the actual upstream Romanian files, plus synthetic tests for diacritics, inflections, case handling and missing-dictionary behavior. This integration is not considered verified until the Android workflow's patched-engine test and APK build both pass. Physical-device checks and document-level DOCX tests remain outstanding.


Romanian hyphenation is intentionally disabled in this first implementation. Until Romanian-specific patterns are separately sourced, licence-reviewed and tested, the engine must not apply English hyphenation patterns to Romanian words. A regression test protects this behavior. Romanian grammar checks and ranked spelling suggestions also remain disabled rather than being approximated with English rules.
