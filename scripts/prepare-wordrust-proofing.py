#!/usr/bin/env python3
"""Apply Romanian Hunspell proofing support to the pinned WordCraft engine."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
ENGINE = ROOT / "vendor/wordcraft-android/crates/proof/src"
LANG, LIB, RO = ENGINE / "lang.rs", ENGINE / "lib.rs", ENGINE / "ro/mod.rs"

def patch(path, old, new, label):
    s = path.read_text(encoding="utf-8")
    if new in s:
        return
    if old not in s:
        raise SystemExit(f"Upstream anchor missing in {label}: {old[:80]!r}")
    path.write_text(s.replace(old, new, 1), encoding="utf-8")

for p in (LANG, LIB):
    if not p.is_file():
        raise SystemExit(f"Missing pinned engine source: {p}")

patch(LANG, "    Cs,\n", "    Cs,\n    /// Romanian: spelling against an installed Romanian Hunspell dictionary.\n    Ro,\n", "ProofLang enum")
patch(LANG,
"pub const PROOFED: [ProofLang; 8] =\n        [ProofLang::En, ProofLang::Pl, ProofLang::Pt, ProofLang::It, ProofLang::Hr, ProofLang::Tr, ProofLang::Ru, ProofLang::Cs];",
"pub const PROOFED: [ProofLang; 9] =\n        [ProofLang::En, ProofLang::Pl, ProofLang::Pt, ProofLang::It, ProofLang::Hr, ProofLang::Tr, ProofLang::Ru, ProofLang::Cs, ProofLang::Ro];",
"proofed list")
patch(LANG,
"        } else if primary.eq_ignore_ascii_case(\"cs\") || primary.eq_ignore_ascii_case(\"ces\") || primary.eq_ignore_ascii_case(\"cze\") {\n            ProofLang::Cs\n        } else {",
"        } else if primary.eq_ignore_ascii_case(\"cs\") || primary.eq_ignore_ascii_case(\"ces\") || primary.eq_ignore_ascii_case(\"cze\") {\n            ProofLang::Cs\n        } else if primary.eq_ignore_ascii_case(\"ro\") || primary.eq_ignore_ascii_case(\"ron\") {\n            ProofLang::Ro\n        } else {", "tag resolver")
patch(LANG,
"            ProofLang::Cs => \"cs\",\n            ProofLang::Other => \"\",",
"            ProofLang::Cs => \"cs\",\n            ProofLang::Ro => \"ro\",\n            ProofLang::Other => \"\",", "language code")
patch(LANG,
"        for t in [\"fr-FR\", \"de\", \"x-none\", \"ja-JP\", \"plx\", \"bgx\", \"trx\", \"csx\", \"e\", \"-\"] {",
"        for t in [\"ro\", \"ro-RO\", \"RO_ro\", \"ron\", \" ro-RO \"] {\n            assert_eq!(ProofLang::from_tag(Some(t)), ProofLang::Ro, \"{t}\");\n        }\n        assert_eq!(ProofLang::Ro.code(), \"ro\");\n        assert!(ProofLang::Ro.is_proofed() && ProofLang::PROOFED.contains(&ProofLang::Ro));\n        for t in [\"fr-FR\", \"de\", \"x-none\", \"ja-JP\", \"plx\", \"bgx\", \"trx\", \"csx\", \"e\", \"-\"] {", "tag tests")

patch(LIB, "pub mod ru;\npub mod tr;", "pub mod ru;\npub mod ro;\npub mod tr;", "proof modules")
patch(LIB, "    tr::reload_dictionary();\n    DICTIONARY_GENERATION.fetch_add(1, Ordering::Relaxed);",
"    tr::reload_dictionary();\n    ro::reload_dictionary();\n    DICTIONARY_GENERATION.fetch_add(1, Ordering::Relaxed);", "dictionary reload")
patch(LIB, "        (ProofLang::Tr, tr::installed_path()),\n    ]",
"        (ProofLang::Tr, tr::installed_path()),\n        (ProofLang::Ro, ro::installed_path()),\n    ]", "installed dictionaries")
patch(LIB, "        ProofLang::Pl => dictionary_needed(ProofLang::Pl, pl::has_dictionary()),\n        ProofLang::Pt => dictionary_needed(ProofLang::Pt, pt::has_dictionary()),",
"        ProofLang::Pl => dictionary_needed(ProofLang::Pl, pl::has_dictionary()),\n        ProofLang::Pt => dictionary_needed(ProofLang::Pt, pt::has_dictionary()),\n        ProofLang::Ro => dictionary_needed(ProofLang::Ro, ro::has_dictionary()),", "missing dictionary")
patch(LIB, "        ProofLang::Pt => Some(\"pt_BR\"),\n        _ => None,",
"        ProofLang::Pt => Some(\"pt_BR\"),\n        ProofLang::Ro => Some(\"ro_RO\"),\n        _ => None,", "dictionary id")
patch(LIB, "        ProofLang::Cs => \"Možná pravopisná chyba\",\n        _ => \"Possible spelling mistake\",",
"        ProofLang::Cs => \"Možná pravopisná chyba\",\n        ProofLang::Ro => \"Posibilă greșeală de ortografie\",\n        _ => \"Possible spelling mistake\",", "Romanian issue text")
patch(LIB, "        ProofLang::Cs => accepted_by_options(word, opts) || cs::is_correct(word),\n        ProofLang::Bg | ProofLang::Other => true,",
"        ProofLang::Cs => accepted_by_options(word, opts) || cs::is_correct(word),\n        ProofLang::Ro => accepted_by_options(word, opts) || ro::is_correct(word),\n        ProofLang::Bg | ProofLang::Other => true,", "spelling dispatch")
patch(LIB, "        ProofLang::Cs => cs::suggest(word, max),\n        ProofLang::Bg | ProofLang::Other => Vec::new(),",
"        ProofLang::Cs => cs::suggest(word, max),\n        ProofLang::Ro => Vec::new(),\n        ProofLang::Bg | ProofLang::Other => Vec::new(),", "suggestion dispatch")
patch(LIB, "        ProofLang::Cs => cs::grammar::check(text),\n        ProofLang::Bg | ProofLang::Other => Vec::new(),",
"        ProofLang::Cs => cs::grammar::check(text),\n        ProofLang::Ro | ProofLang::Bg | ProofLang::Other => Vec::new(),", "grammar dispatch")

RO.parent.mkdir(parents=True, exist_ok=True)
module = r'''//! Romanian spelling proofing through a Hunspell ro_RO dictionary.
//!
//! Android must copy the licence-approved .aff/.dic pair from app assets into its private
//! dictionaries folder and configure that folder before proofing starts. Until then Romanian
//! text is left unmarked rather than checked against another language.

use std::sync::{Arc, RwLock};
use crate::affix::AffixDict;

static DICT: RwLock<Option<Arc<AffixDict>>> = RwLock::new(None);
const NAMES: &[&str] = &["ro_RO", "ro-RO", "ro"];

pub fn dictionary() -> Arc<AffixDict> {
    if let Some(d) = DICT.read().unwrap_or_else(|e| e.into_inner()).as_ref() {
        return d.clone();
    }
    let loaded = Arc::new(load_installed());
    let mut slot = DICT.write().unwrap_or_else(|e| e.into_inner());
    slot.get_or_insert(loaded).clone()
}

fn load_installed() -> AffixDict {
    let Some((aff, dic)) = crate::hunspell::find(NAMES) else {
        log::info!("Romanian spelling: no Hunspell ro_RO dictionary installed");
        return AffixDict::default();
    };
    crate::hunspell::load(&aff, &dic).unwrap_or_else(|e| {
        log::warn!("Romanian spelling: {e}");
        AffixDict::default()
    })
}

pub fn install_dictionary(aff: &str, dic: &str) -> Result<(), String> {
    let d = AffixDict::from_hunspell(aff, dic, &[])?;
    *DICT.write().unwrap_or_else(|e| e.into_inner()) = Some(Arc::new(d));
    Ok(())
}

pub fn reload_dictionary() {
    *DICT.write().unwrap_or_else(|e| e.into_inner()) = None;
}

pub fn installed_path() -> Option<std::path::PathBuf> {
    crate::hunspell::find(NAMES).map(|(_, dic)| dic)
}

pub fn has_dictionary() -> bool {
    !dictionary().is_empty()
}

pub fn is_correct(word: &str) -> bool {
    is_correct_with(&dictionary(), word)
}

pub fn is_correct_with(d: &AffixDict, word: &str) -> bool {
    if d.is_empty() {
        return true;
    }
    let w = word.trim_matches(|c: char| !c.is_alphanumeric() && c != '\'' && c != '’');
    let w = w.trim_matches(['\'', '’']);
    let n = w.chars().count();
    if n <= 1 || w.chars().any(|c| c.is_ascii_digit()) || !w.chars().any(char::is_alphabetic) {
        return true;
    }
    if w.chars().all(|c| !c.is_lowercase()) && n <= 6 {
        return true;
    }
    let w = w.replace('’', "'");
    if w.contains('-') {
        return w.split('-').all(|part| part.chars().count() <= 1 || known(d, part));
    }
    known(d, &w)
}

fn known(d: &AffixDict, word: &str) -> bool {
    d.check(word) || crate::in_user_dictionary(&word.to_lowercase())
}

#[cfg(test)]
mod tests {
    use super::*;
    const AFF: &str = "SET UTF-8\nTRY abcdefghijklmnopqrstuvwxyzăâîșț\nSFX S Y 1\nSFX S 0 i .\n";
    const DIC: &str = "13\ncasă\ncopil/S\nșcoală\ncarte\nromân\nlimbă\npâine\nmăr\nțăran\nînger\ncâine\nfrumos\nmail\n";

    fn test_dict() -> AffixDict {
        AffixDict::from_hunspell(AFF, DIC, &[]).expect("small UTF-8 test dictionary is valid")
    }

    #[test]
    fn romanian_diacritics_and_inflections_are_checked() {
        let d = test_dict();
        for word in ["casă", "copil", "copili", "școală", "român", "limbă", "pâine", "măr", "țăran", "înger", "câine"] {
            assert!(is_correct_with(&d, word), "{word}");
        }
        for word in ["casaă", "scoala", "romin", "limba", "paine", "inger", "caine"] {
            assert!(!is_correct_with(&d, word), "{word}");
        }
    }

    #[test]
    fn uppercase_numbers_and_hyphenated_words_follow_editor_rules() {
        let d = test_dict();
        for word in ["CASĂ", "Român", "2026", "e-mail", "casă-copil"] {
            assert!(is_correct_with(&d, word), "{word}");
        }
    }

    #[test]
    fn missing_dictionary_does_not_flag_everything() {
        assert!(is_correct_with(&AffixDict::default(), "cuvânt"));
    }
}
'''
if RO.exists():
    if "Romanian spelling proofing through a Hunspell" not in RO.read_text(encoding="utf-8"):
        raise SystemExit(f"Refusing to overwrite existing module: {RO}")
else:
    RO.write_text(module, encoding="utf-8")

print("Romanian proofing overlay applied: language tags, Hunspell lifecycle, spelling dispatch and tests.")
print("Grammar, ranked suggestions and Android dictionary asset bootstrap remain separate tasks.")
