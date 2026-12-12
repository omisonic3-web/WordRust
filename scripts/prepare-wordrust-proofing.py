#!/usr/bin/env python3
"""Apply Romanian Hunspell proofing support to the pinned WordCraft engine."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
ENGINE = ROOT / "vendor/wordcraft-android/crates/proof/src"
ANDROID = ROOT / "vendor/wordcraft-android/apps/wordcraft-android/android"
APP_MAIN = ANDROID / "app/src/main"
LANG, LIB, HYPHEN, RO = ENGINE / "lang.rs", ENGINE / "lib.rs", ENGINE / "hyphen.rs", ENGINE / "ro/mod.rs"

def patch(path, old, new, label):
    s = path.read_text(encoding="utf-8")
    if new in s:
        return
    if old not in s:
        raise SystemExit(f"Upstream anchor missing in {label}: {old[:80]!r}")
    path.write_text(s.replace(old, new, 1), encoding="utf-8")

for p in (LANG, LIB, HYPHEN):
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
patch(HYPHEN, "    if lang == ProofLang::Pl {",
"    // Until Romanian patterns are added, never apply English syllable patterns to Romanian text.\n    if lang == ProofLang::Ro {\n        return (vec![], Source::None);\n    }\n    if lang == ProofLang::Pl {", "Romanian hyphenation fallback")
patch(HYPHEN,
"    #[test]\n    fn bulgarian_words_follow_the_bulgarian_rules() {",
"    #[test]\n    fn romanian_without_patterns_never_uses_english_hyphenation() {\n        for word in [\"hyphenation\", \"typography\", \"internationalization\"] {\n            assert!(hyphen_points_in(word, &Limits::default(), ProofLang::Ro).is_empty(), \"{word}\");\n        }\n    }\n\n    #[test]\n    fn bulgarian_words_follow_the_bulgarian_rules() {", "Romanian hyphenation regression test")

patch(LIB, "    tr::reload_dictionary();\n    DICTIONARY_GENERATION.fetch_add(1, Ordering::Relaxed);",
"    tr::reload_dictionary();\n    ro::reload_dictionary();\n    DICTIONARY_GENERATION.fetch_add(1, Ordering::Relaxed);", "dictionary reload")
patch(LIB,
"        assert_eq!(found.last().map(|(lang, _)| *lang), Some(ProofLang::Tr));",
"        assert_eq!(found.last().map(|(lang, _)| *lang), Some(ProofLang::Ro));", "installed dictionary ordering test")
patch(LIB,
"        // Turkish has no test dictionary to put in the folder; it's listed after the others.\n        let found = installed_dictionaries();",
"        // Romanian is the final registered language in the installed-dictionaries list.\n        let found = installed_dictionaries();", "installed dictionary ordering comment")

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
        AffixDict::from_hunspell(AFF, DIC, &[]).unwrap_or_default()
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
    fn upstream_romanian_dictionary_parses_and_checks_words() {
        let parsed = AffixDict::from_hunspell(
            include_str!("../../../../../../assets/romanian-hunspell/ro_RO.aff"),
            include_str!("../../../../../../assets/romanian-hunspell/ro_RO.dic"),
            &[],
        );
        assert!(parsed.is_ok(), "upstream Romanian Hunspell files must parse: {parsed:?}");
        let d = parsed.unwrap_or_default();
        assert!(!d.is_empty(), "the real Romanian dictionary must not be empty");
        for word in ["casă", "copil", "școală", "România", "învățământ", "frumos"] {
            assert!(d.check(word), "expected dictionary word: {word}");
        }
        for word in ["scoala", "romin", "invatzamant", "xqzvromania"] {
            assert!(!d.check(word), "expected misspelling: {word}");
        }
    }

    #[test]
    fn bundled_dictionary_loads_through_the_hunspell_file_loader() {
        let dir = std::env::temp_dir().join(format!("wordrust-ro-hunspell-{}", std::process::id()));
        std::fs::create_dir_all(&dir).unwrap();
        let aff = dir.join("ro_RO.aff");
        let dic = dir.join("ro_RO.dic");
        std::fs::write(&aff, include_str!("../../../../../../assets/romanian-hunspell/ro_RO.aff")).unwrap();
        std::fs::write(&dic, include_str!("../../../../../../assets/romanian-hunspell/ro_RO.dic")).unwrap();
        let pair = crate::hunspell::find_in(&dir, NAMES);
        assert!(pair.is_some(), "the Romanian Hunspell pair must be discovered");
        let (found_aff, found_dic) = pair.unwrap_or_else(|| (aff.clone(), dic.clone()));
        let loaded = crate::hunspell::load(&found_aff, &found_dic);
        assert!(loaded.is_ok(), "the bundled dictionary must load from disk: {loaded:?}");
        let dictionary = loaded.unwrap_or_default();
        assert!(dictionary.check("învățământ"));
        assert!(!dictionary.check("invatzamant"));
        let _ = std::fs::remove_dir_all(&dir);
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

# Ship the reviewed dictionary and its notices as Android assets, then install it into app-private storage.
source_assets = ROOT / "assets/romanian-hunspell"
target_assets = APP_MAIN / "assets/dictionaries"
required = ["ro_RO.aff", "ro_RO.dic", "README_EN.txt", "COPYING.MPL", "NOTICE.md"]
for name in required:
    source = source_assets / name
    if not source.is_file() or source.stat().st_size == 0:
        raise SystemExit(f"Required Romanian dictionary asset missing: {source}")
target_assets.mkdir(parents=True, exist_ok=True)
for name in required:
    (target_assets / name).write_bytes((source_assets / name).read_bytes())

application = APP_MAIN / "java/io/github/artcraftandroid/wordcraft/WordcraftApplication.kt"
if not application.is_file():
    raise SystemExit(f"Android application entry point missing: {application}")
app_source = application.read_text(encoding="utf-8")
old_start = '                installDocumentFonts(File(filesDir, ".fonts"))'
new_start = '''                val dictionaries = File(filesDir, "dictionaries")
                installRomanianDictionary(dictionaries)
                Os.setenv("WORDCRAFT_DICTIONARIES", dictionaries.absolutePath, true)
                installDocumentFonts(File(filesDir, ".fonts"))'''
if new_start not in app_source:
    if old_start not in app_source:
        raise SystemExit("Could not locate safe dictionary initialization point in WordcraftApplication.kt")
    app_source = app_source.replace(old_start, new_start, 1)
marker = '    private fun installDocumentFonts(dir: File) {'
installer = '''    /** The offline Romanian Hunspell dictionary, copied only when its pinned version changes. */
    private fun installRomanianDictionary(dir: File) {
        val version = "ro_RO-3.3.10-LO-79195b0"
        val marker = File(dir, ".wordrust-ro-version")
        val aff = File(dir, "ro_RO.aff")
        val dic = File(dir, "ro_RO.dic")
        if (marker.isFile && runCatching { marker.readText() == version }.getOrDefault(false) && aff.isFile && dic.isFile) return
        dir.mkdirs()
        for (name in listOf("ro_RO.aff", "ro_RO.dic")) {
            assets.open("dictionaries/$name").use { input ->
                File(dir, name).outputStream().use { output -> input.copyTo(output) }
            }
        }
        assets.open("dictionaries/README_EN.txt").use { input ->
            File(dir, "README_EN.txt").outputStream().use { output -> input.copyTo(output) }
        }
        assets.open("dictionaries/COPYING.MPL").use { input ->
            File(dir, "COPYING.MPL").outputStream().use { output -> input.copyTo(output) }
        }
        assets.open("dictionaries/NOTICE.md").use { input ->
            File(dir, "NOTICE.md").outputStream().use { output -> input.copyTo(output) }
        }
        marker.writeText(version)
    }

'''
if "private fun installRomanianDictionary(dir: File)" not in app_source:
    if marker not in app_source:
        raise SystemExit("Could not locate WordcraftApplication helper insertion point")
    app_source = app_source.replace(marker, installer + marker, 1)
application.write_text(app_source, encoding="utf-8")

print("Romanian proofing overlay applied: language tags, Hunspell lifecycle, Android offline dictionary assets and regression tests.")
print("Grammar, ranked suggestions and Android dictionary asset bootstrap remain separate tasks.")
