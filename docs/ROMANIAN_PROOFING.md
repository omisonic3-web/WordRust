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
