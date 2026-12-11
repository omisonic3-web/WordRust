#!/usr/bin/env python3
"""Apply the maintained WordRust Romanian start-screen overlay to the pinned engine."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "vendor/wordcraft-android/apps/wordcraft-android/android/app/src/main/java/io/github/artcraftandroid/wordcraft/ui/StartScreen.kt"

REPLACEMENTS = {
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

if not SOURCE.is_file():
    raise SystemExit(f"Nu găsesc sursa interfeței: {SOURCE}")

text = SOURCE.read_text(encoding="utf-8")
for old, new in REPLACEMENTS.items():
    if old not in text:
        if new in text:
            continue
        raise SystemExit(f"Nu am găsit textul așteptat pentru localizare: {old}")
    text = text.replace(old, new, 1)

SOURCE.write_text(text, encoding="utf-8")
print(f"Localizarea ecranului principal WordRust a fost aplicată ({len(REPLACEMENTS)} înlocuiri verificate).")
