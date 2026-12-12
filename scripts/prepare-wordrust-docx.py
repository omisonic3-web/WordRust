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
}
"""

    extra = r"""


/// WordRust regression: Romanian text, language metadata, table content and embedded media
/// survive a DOCX save/reopen cycle together.
#[test]
fn wordrust_romanian_table_and_image_round_trip() {
    let ro = CharProps { lang: Some("ro-RO".into()), ..Default::default() };
    let original = "Ăă Ââ Îî Șș Țț — tabel WordRust";
    let mut doc = Document::new();
    let png = tiny_png();
    let media = doc.add_media(png.clone(), "png");
    let mut paragraph = para_runs(&[(original, ro)]);
    paragraph.insert_object(
        paragraph.len(),
        InlineObject::Image {
            media: media.clone(),
            w: 24.0,
            h: 16.0,
            alt: "Imagine de test".into(),
            float: Float::default(),
            crop: [0.0; 4],
            ole: None,
            effects: Default::default(),
            framing: Default::default(),
            svg: None,
        },
        &CharProps::default(),
    ).unwrap();

    let mut table = Table::new(1, 1, 468.0);
    table.rows[0].cells[0].blocks = vec![para_block(paragraph)];
    doc.body = vec![Arc::new(Block::Table(table))];

    let reopened = rt(&doc);
    let reopened_table = reopened.body[0].as_table().expect("table");
    let cell_paragraph = reopened_table.rows[0].cells[0].blocks[0].as_para().expect("cell paragraph");
    assert_eq!(cell_paragraph.text, format!("{original}\u{FFFC}"));
    assert_eq!(cell_paragraph.runs[0].props.lang.as_deref(), Some("ro-RO"));
    assert_eq!(cell_paragraph.objects.len(), 1);
    assert!(matches!(&cell_paragraph.objects[0], InlineObject::Image { alt, .. } if alt == "Imagine de test"));
    assert_eq!(reopened.media.get(&media).map(|bytes| bytes.as_slice()), Some(png.as_slice()));
}

"""
    source += extra

    target.write_text(source, encoding="utf-8")
    print("WordRust Romanian DOCX regression test applied.")
else:
    print("WordRust Romanian DOCX regression test already present.")
