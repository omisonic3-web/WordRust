//! WordRust document core.
//!
//! The first version deliberately defines a small, format-neutral document
//! model. DOCX parsing/writing will be added only after compatibility and
//! package-preservation tests are in place.

/// Explicit character formatting. None means inherit the surrounding style.
#[derive(Debug, Clone, Default, PartialEq, Eq)]
pub struct CharacterFormat {
    pub bold: Option<bool>,
    pub italic: Option<bool>,
    pub underline: Option<bool>,
    pub font_family: Option<String>,
    pub font_size_half_points: Option<u16>,
    /// sRGB color as RRGGBB, without a leading hash.
    pub color_rgb: Option<String>,
}

/// A contiguous piece of text with the same character formatting.
#[derive(Debug, Clone, Default, PartialEq, Eq)]
pub struct TextRun {
    pub text: String,
    pub format: CharacterFormat,
}

#[derive(Debug, Clone, Copy, Default, PartialEq, Eq)]
pub enum Alignment {
    #[default]
    Start,
    Center,
    End,
    Justify,
}

#[derive(Debug, Clone, Default, PartialEq, Eq)]
pub struct ParagraphFormat {
    pub alignment: Alignment,
    pub space_before_twips: Option<u32>,
    pub space_after_twips: Option<u32>,
    pub line_spacing_twips: Option<u32>,
    pub style_id: Option<String>,
}

#[derive(Debug, Clone, Default, PartialEq, Eq)]
pub struct Paragraph {
    pub runs: Vec<TextRun>,
    pub format: ParagraphFormat,
}

impl Paragraph {
    pub fn plain_text(&self) -> String {
        self.runs
            .iter()
            .map(|run| run.text.as_str())
            .collect()
    }
}

#[derive(Debug, Clone, Default, PartialEq, Eq)]
pub struct Document {
    pub title: Option<String>,
    pub paragraphs: Vec<Paragraph>,
}

impl Document {
    pub fn plain_text(&self) -> String {
        self.paragraphs
            .iter()
            .map(Paragraph::plain_text)
            .collect::<Vec<_>>()
            .join("\n")
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn paragraph_joins_runs_without_losing_order() {
        let paragraph = Paragraph {
            runs: vec![
                TextRun {
                    text: "Word".into(),
                    ..Default::default()
                },
                TextRun {
                    text: "Rust".into(),
                    ..Default::default()
                },
            ],
            ..Default::default()
        };
        assert_eq!(paragraph.plain_text(), "WordRust");
    }

    #[test]
    fn document_joins_paragraphs_with_newlines() {
        let document = Document {
            title: Some("Test".into()),
            paragraphs: vec![
                Paragraph {
                    runs: vec![TextRun {
                        text: "First".into(),
                        ..Default::default()
                    }],
                    ..Default::default()
                },
                Paragraph {
                    runs: vec![TextRun {
                        text: "Second".into(),
                        ..Default::default()
                    }],
                    ..Default::default()
                },
            ],
        };
        assert_eq!(document.plain_text(), "First\nSecond");
    }

    #[test]
    fn formatting_is_optional_and_inheritable() {
        let format = CharacterFormat::default();
        assert_eq!(format.bold, None);
        assert_eq!(format.font_size_half_points, None);
    }
}
