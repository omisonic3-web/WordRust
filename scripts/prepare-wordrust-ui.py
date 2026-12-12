#!/usr/bin/env python3
"""Apply maintained Romanian overlays to the pinned WordCraft Android UI."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ANDROID = ROOT / "vendor/wordcraft-android/apps/wordcraft-android/android/app/src/main"
START_SCREEN = ANDROID / "java/io/github/artcraftandroid/wordcraft/ui/StartScreen.kt"
PALETTE = ANDROID / "java/io/github/artcraftandroid/wordcraft/ui/editor/Palette.kt"

START_REPLACEMENTS = {
    'Text(tab, color = WordColors.OnPill, fontSize = 20.sp, fontWeight = FontWeight.Medium, modifier = Modifier.weight(1f))':
        'Text(if (tab == "Recent") "Recente" else "Deschide", color = WordColors.OnPill, fontSize = 20.sp, fontWeight = FontWeight.Medium, modifier = Modifier.weight(1f))',
    'BottomTab("Recent", LucideIcons.Clock, tab == "Recent", Modifier.weight(1f))':
        'BottomTab("Recente", LucideIcons.Clock, tab == "Recent", Modifier.weight(1f))',
    'BottomTab("Open", LucideIcons.FolderOpen, tab == "Open", Modifier.weight(1f))':
        'BottomTab("Deschide", LucideIcons.FolderOpen, tab == "Open", Modifier.weight(1f))',
    '-> "Today"': '-> "Astăzi"',
    '-> "Yesterday"': '-> "Ieri"',
    '-> "This week"': '-> "Săptămâna aceasta"',
    '-> "Earlier"': '-> "Mai demult"',
    'listOf("Today", "Yesterday", "This week", "Earlier")':
        'listOf("Astăzi", "Ieri", "Săptămâna aceasta", "Mai demult")',
    'Text("Documents you open show here."': 'Text("Documentele deschise vor apărea aici."',
    '"Open a document"': '"Deschide un document"',
    '"Add to Home screen"': '"Adaugă pe ecranul principal"',
    '"Remove from list"': '"Elimină din listă"',
    '"Browse"': '"Răsfoiește"',
    '"Documents on this phone and in your file apps"': '"Documente de pe telefon și din aplicațiile de fișiere"',
    '"New blank document"': '"Document nou"',
    '"Start writing"': '"Începe să scrii"',
    'Text("New"': 'Text("Nou"',
    '"Blank document" to "blank"': '"Document gol" to "blank"',
    '"An empty page"': '"Pagină goală"',
    '"Sample" to "sample"': '"Exemplu" to "sample"',
    '"Letter" to "letter"': '"Scrisoare" to "letter"',
    '"Resume" to "resume"': '"CV" to "resume"',
    '"Report" to "report"': '"Raport" to "report"',
    '"A WordCraft template"': '"Șablon WordRust"',
}

LABELS = {
    "Home": "Acasă", "Insert": "Inserare", "Draw": "Desenare", "Layout": "Aspect",
    "Review": "Revizuire", "View": "Vizualizare", "Font Size": "Dimensiune font",
    "Highlight": "Evidențiere", "Font Color": "Culoare font", "More Colors": "Mai multe culori",
    "More Formatting": "Mai multe opțiuni de formatare", "Change Case": "Majuscule/minuscule",
    "Bullets": "Marcatori", "Numbering": "Numerotare", "Paragraph Formatting": "Formatare paragraf",
    "Special Indent": "Indentare specială", "Line Spacing": "Spațiere rânduri",
    "Styles": "Stiluri", "Delete": "Ștergere", "Insert Rows and Columns": "Inserare rânduri și coloane",
    "Style Options": "Opțiuni de stil", "Table Styles": "Stiluri tabel", "Shading": "Umbrire",
    "Alignment": "Aliniere", "Text Rotation": "Rotire text", "AutoFit": "Potrivire automată",
    "Distribute": "Distribuire", "Picture Effects": "Efecte imagine", "Wrap Text": "Încadrare text",
    "Arrange": "Aranjare", "Fill": "Umplere", "Outline": "Contur", "Graphics Effects": "Efecte grafice",
    "Shape Styles": "Stiluri formă", "Chart Title": "Titlu diagramă", "Data Labels": "Etichete de date",
    "Shadow": "Umbră", "Reflection": "Reflexie", "Crop Picture": "Decupare imagine",
    "Picture Position": "Poziție imagine", "Crop Position": "Poziție decupare", "Elements": "Elemente",
    "Legend": "Legendă", "Add Shape": "Adaugă formă", "Colors": "Culori", "Size": "Dimensiune",
    "Alt Text": "Text alternativ", "Header": "Antet", "Footer": "Subsol",
    "Document Info": "Informații document", "Options": "Opțiuni", "Tell me": "Spune-mi",
    "Undo": "Anulează", "Redo": "Refă", "Collapse more options": "Restrânge opțiunile",
    "Bold": "Aldin", "Italic": "Cursiv", "Underline": "Subliniat", "Strikethrough": "Tăiat",
    "Clear Formatting": "Șterge formatarea", "Decrease Indent": "Micșorează indentarea",
    "Increase Indent": "Mărește indentarea", "Left-to-Right": "De la stânga la dreapta",
    "Right-to-Left": "De la dreapta la stânga", "Align Left": "Aliniere la stânga",
    "Center": "Centrare", "Align Right": "Aliniere la dreapta", "Justify": "Aliniere la ambele margini",
    "Find": "Caută", "Theme Colors": "Culori temă", "Standard Colors": "Culori standard",
    "No Color": "Fără culoare", "No Fill": "Fără umplere", "All Fonts": "Toate fonturile",
    "Theme Fonts": "Fonturi temă", "Bring Forward": "Adu în față", "Bring to Front": "Adu în prim-plan",
    "Send Backward": "Trimite în spate", "Send to Back": "Trimite în fundal",
    "Rotate Right 90°": "Rotește la dreapta 90°", "Rotate Left 90°": "Rotește la stânga 90°",
    "Mark as decorative": "Marchează ca decorativ", "Add Bullet": "Adaugă marcator",
    "Promote": "Promovează", "Demote": "Retrogradează", "Recent Styles": "Stiluri recente",
    "Theme Styles": "Stiluri temă", "Presets": "Presetări", "Delete Columns": "Șterge coloanele",
    "Delete Rows": "Șterge rândurile", "Delete Table": "Șterge tabelul",
    "Insert Row Above": "Inserează rând deasupra", "Insert Row Below": "Inserează rând dedesubt",
    "Insert Column Left": "Inserează coloană la stânga", "Insert Column Right": "Inserează coloană la dreapta",
    "Merge Cells": "Îmbină celulele", "Split Cells...": "Scindează celulele...",
    "Header Row": "Rând antet", "Total Row": "Rând total", "Banded Rows": "Rânduri alternante",
    "First Column": "Prima coloană", "Last Column": "Ultima coloană",
    "Banded Columns": "Coloane alternante", "Repeat Header Rows": "Repetă rândurile de antet",
    "Align Top": "Aliniere sus", "Align Middle": "Aliniere la mijloc", "Align Bottom": "Aliniere jos",
    "Crop Graphic": "Decupează elementul grafic", "Reset": "Resetează", "Shape": "Formă",
    "Picture": "Imagine", "Graphics": "Elemente grafice", "Chart": "Diagramă",
    "SmartArt": "SmartArt", "Header & Footer": "Antet și subsol",
}

KOTLIN_LABEL_HELPER = """// WordRust display labels; internal command IDs and state keys remain upstream-compatible.
private fun wordRustLabel(value: String): String = when (value) {
""" + "".join(f'    "{key}" -> "{value}"\\n' for key, value in LABELS.items()) + """    else -> value
}

"""

def apply_replacements(path: Path, replacements: dict[str, str], label: str) -> None:
    if not path.is_file():
        raise SystemExit(f"Nu găsesc sursa {label}: {path}")
    source = path.read_text(encoding="utf-8")
    for old, new in replacements.items():
        if old not in source:
            if new in source:
                continue
            raise SystemExit(f"Nu am găsit textul așteptat în {label}: {old}")
        source = source.replace(old, new, 1)
    path.write_text(source, encoding="utf-8")

apply_replacements(START_SCREEN, START_REPLACEMENTS, "ecranului principal")

if not PALETTE.is_file():
    raise SystemExit(f"Nu găsesc sursa paletei editorului: {PALETTE}")
palette = PALETTE.read_text(encoding="utf-8")
if "private fun wordRustLabel(value: String)" not in palette:
    marker = "/** The palette's height, its rows (47 dp and a 1 dp line), list rows and group bands. */"
    if marker not in palette:
        raise SystemExit("Nu am găsit punctul sigur de inserare a traducerilor în Palette.kt")
    palette = palette.replace(marker, KOTLIN_LABEL_HELPER + marker, 1)

PALETTE_REPLACEMENTS = {
    'Text(tab, color = if (current) WordColors.OnPopupCurrent else WordColors.OnPopup, fontSize = 18.sp, modifier = Modifier.padding(start = 16.dp))':
        'Text(wordRustLabel(tab), color = if (current) WordColors.OnPopupCurrent else WordColors.OnPopup, fontSize = 18.sp, modifier = Modifier.padding(start = 16.dp))',
    'Text(tab, color = WordColors.Accent, fontSize = 18.sp, maxLines = 1)':
        'Text(wordRustLabel(tab), color = WordColors.Accent, fontSize = 18.sp, maxLines = 1)',
    'Text(title, color = WordColors.Accent, fontSize = 18.sp, maxLines = 1, overflow = TextOverflow.Ellipsis, modifier = Modifier.weight(1f).padding(start = 16.dp))':
        'Text(wordRustLabel(title), color = WordColors.Accent, fontSize = 18.sp, maxLines = 1, overflow = TextOverflow.Ellipsis, modifier = Modifier.weight(1f).padding(start = 16.dp))',
    'Text(label, color = if (enabled) WordColors.OnSurface else WordColors.Disabled, fontSize = 16.sp, maxLines = 1, overflow = TextOverflow.Ellipsis, modifier = Modifier.weight(1f))':
        'Text(wordRustLabel(label), color = if (enabled) WordColors.OnSurface else WordColors.Disabled, fontSize = 16.sp, maxLines = 1, overflow = TextOverflow.Ellipsis, modifier = Modifier.weight(1f))',
    'Text(label, color = WordColors.OnSurface, fontSize = 16.sp)':
        'Text(wordRustLabel(label), color = WordColors.OnSurface, fontSize = 16.sp)',
    'Text(title, color = WordColors.OnSurface, fontSize = 14.sp, modifier = Modifier.padding(start = 16.dp))':
        'Text(wordRustLabel(title), color = WordColors.OnSurface, fontSize = 14.sp, modifier = Modifier.padding(start = 16.dp))',
    'Text("The $tab tab is on its way.", color = WordColors.OnSurface, fontSize = 15.sp)':
        'Text("Fila \${wordRustLabel(tab)} va fi disponibilă în curând.", color = WordColors.OnSurface, fontSize = 15.sp)',
    'contentDescription = "$tab tab"':
        'contentDescription = "Fila \${wordRustLabel(tab)}"',
    'contentDescription = "Tab menu, $tab selected"':
        'contentDescription = "Meniu file, \${wordRustLabel(tab)} selectată"',
    'contentDescription = "$label list item"':
        'contentDescription = "\${wordRustLabel(label)}"',
    'if (label != null) contentDescription = label':
        'if (label != null) contentDescription = wordRustLabel(label)',
    'contentDescription = description ?: "$label menu"':
        'contentDescription = description ?: "Meniu \${wordRustLabel(label)}"',
}
for old, new in PALETTE_REPLACEMENTS.items():
    if old not in palette:
        if new in palette:
            continue
        raise SystemExit(f"Nu am găsit textul așteptat în Palette.kt: {old}")
    palette = palette.replace(old, new)
PALETTE.write_text(palette, encoding="utf-8")

print(f"Localizarea WordRust a fost aplicată: {len(START_REPLACEMENTS)} texte pe ecranul principal și {len(LABELS)} etichete pentru editor.")
