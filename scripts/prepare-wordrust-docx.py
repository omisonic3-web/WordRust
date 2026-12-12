#!/usr/bin/env python3
"""Apply WordRust-owned DOCX regression tests to the pinned WordCraft submodule."""
from pathlib import Path

target = Path("vendor/wordcraft-android/crates/docx/tests/roundtrip.rs")
if not target.is_file():
    raise SystemExit(f"Pinned WordCraft DOCX test file not found: {target}")

source = target.read_text(encoding="utf-8")
marker = "fn wordrust_romanian_diacritics_and_language_round_trip()"
if marker not in source:
    source += r"""

/// WordRust regression: Romanian text and its explicit language tag must survive DOCX save/reopen.
#[test]
fn wordrust_romanian_diacritics_and_language_round_trip() {
    let ro = CharProps { lang: Some("ro-RO".into()), ..Default::default() };
    let en = CharProps { lang: Some("en-US".into()), ..Default::default() };
    let original = "Ăă Ââ Îî Șș Țț — document WordRust";
    let doc = doc_with(vec![para_runs(&[(original, ro.clone()), (" English text", en.clone())])]);

    let reopened = rt(&doc);
    let paragraphs = paras(&reopened);
    assert_eq!(paragraphs.len(), 1);
    assert_eq!(paragraphs[0].text, format!("{original} English text"));
    assert_eq!(paragraphs[0].runs.len(), 2);
    assert_eq!(paragraphs[0].runs[0].props.lang.as_deref(), Some("ro-RO"));
    assert_eq!(paragraphs[0].runs[1].props.lang.as_deref(), Some("en-US"));
    assert_eq!(paragraphs[0].runs[0].text.as_bytes(), original.as_bytes());
}
"""
    target.write_text(source, encoding="utf-8")
    print("WordRust Romanian DOCX regression test applied.")
else:
    print("WordRust Romanian DOCX regression test already present.")
