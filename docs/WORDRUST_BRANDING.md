# WordRust Android branding

The pinned WordCraft submodule remains an upstream dependency. This repository applies a small, repeatable branding overlay instead of editing the submodule's source history.

Run from PowerShell at the WordRust repository root:

```powershell
.\scripts\prepare-wordrust.ps1
```

The script:
- changes the Android install ID to `ro.wordrust.app` (debug builds use `ro.wordrust.app.debug`);
- changes the launcher/app label and the Android “Open with” label to WordRust;
- changes the Gradle root project name to WordRust;
- adds Romanian resource strings for the app label and “Deschide în WordRust”.

The Kotlin namespace deliberately stays `io.github.artcraftandroid.wordcraft` for now. It is an internal source namespace used by the upstream app and generated UniFFI/Lucide sources; changing it safely requires a complete package migration and reference audit. The installed app identity is already separate from that namespace.

The script modifies files inside the submodule working tree. These changes are local build overlays and are not committed into the upstream submodule. Re-run the script after reinitializing or updating the submodule.

This is the first branding pass, not a finished visual redesign. Upstream attribution, font/icon licences and notices must remain intact.
