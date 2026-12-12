$ErrorActionPreference = "Stop"

$repoRoot = Split-Path -Parent $PSScriptRoot
$androidRoot = Join-Path $repoRoot "vendor/wordcraft-android/apps/wordcraft-android/android"
$gradleFile = Join-Path $androidRoot "app/build.gradle.kts"
$stringsFile = Join-Path $androidRoot "app/src/main/res/values/strings.xml"
$settingsFile = Join-Path $androidRoot "settings.gradle.kts"
$appGradleFile = Join-Path $androidRoot "app/build.gradle.kts"
$versionsFile = Join-Path $androidRoot "gradle/libs.versions.toml"
$romanianDir = Join-Path $androidRoot "app/src/main/res/values-ro"

foreach ($file in @($gradleFile, $stringsFile, $settingsFile)) {
    if (-not (Test-Path $file)) {
        throw "Nu gasesc $file. Cloneaza WordRust cu --recurse-submodules si ruleaza scriptul din repository."
    }
}

# Keep the upstream Kotlin namespace intact: only the install identity changes.
$gradle = Get-Content -Raw -Encoding UTF8 $gradleFile
$gradle = $gradle.Replace('applicationId = "io.github.artcraftandroid.wordcraft"', 'applicationId = "ro.wordrust.app"')
if ($gradle -notmatch 'applicationId = "ro\.wordrust\.app"') {
    throw "Nu am putut identifica applicationId-ul upstream; scriptul s-a oprit fara sa continue."
}
Set-Content -Path $gradleFile -Value $gradle -Encoding UTF8

$strings = Get-Content -Raw -Encoding UTF8 $stringsFile
$strings = $strings.Replace('<string name="app_name">WordCraft</string>', '<string name="app_name">WordRust</string>')
$strings = $strings.Replace('<string name="open_with">Open in WordCraft</string>', '<string name="open_with">Open in WordRust</string>')
if ($strings -notmatch '<string name="app_name">WordRust</string>') {
    throw "Nu am putut actualiza numele aplicatiei in strings.xml."
}
Set-Content -Path $stringsFile -Value $strings -Encoding UTF8

$settings = Get-Content -Raw -Encoding UTF8 $settingsFile
$settings = $settings.Replace('rootProject.name = "WordCraft"', 'rootProject.name = "WordRust"')
Set-Content -Path $settingsFile -Value $settings -Encoding UTF8

# Use stable Android SDK and Kotlin/Compose versions compatible with AGP 9.2.1.
$appGradle = Get-Content -Raw -Encoding UTF8 $appGradleFile
$appGradle = $appGradle.Replace('compileSdk = 37', 'compileSdk = 36')
Set-Content -Path $appGradleFile -Value $appGradle -Encoding UTF8
$versions = Get-Content -Raw -Encoding UTF8 $versionsFile
$versions = $versions.Replace('kotlin = "2.3.21"', 'kotlin = "2.4.20"')
$versions = $versions.Replace('composeBom = "2026.09.00"', 'composeBom = "2026.06.00"')
Set-Content -Path $versionsFile -Value $versions -Encoding UTF8

New-Item -ItemType Directory -Force -Path $romanianDir | Out-Null
@'
<?xml version="1.0" encoding="utf-8"?>
<resources>
    <string name="app_name">WordRust</string>
    <string name="open_with">Deschide în WordRust</string>
</resources>
'@ | Set-Content -Path (Join-Path $romanianDir "strings.xml") -Encoding UTF8

$uiScript = Join-Path $repoRoot "scripts/prepare-wordrust-ui.py"
if (Get-Command python -ErrorAction SilentlyContinue) {
    python $uiScript
} elseif (Get-Command py -ErrorAction SilentlyContinue) {
    py -3 $uiScript
} else {
    throw "Python 3 este necesar pentru aplicarea localizarii WordRust. Instaleaza Python 3 si reia scriptul."
}

$proofingScript = Join-Path $repoRoot "scripts/prepare-wordrust-proofing.py"
if (Get-Command python -ErrorAction SilentlyContinue) {
    python $proofingScript
} elseif (Get-Command py -ErrorAction SilentlyContinue) {
    py -3 $proofingScript
} else {
    throw "Python 3 este necesar pentru integrarea verificarii ortografice romanesti."
}

Write-Host "Identitatea WordRust si configurarile Android compatibile au fost aplicate."
Write-Host "Application ID: ro.wordrust.app (debug: ro.wordrust.app.debug)"
Write-Host "Kotlin 2.4.20, Compose BOM 2026.06.00 si compileSdk 36 sunt setate pentru build local."
Write-Host "Namespace-ul Kotlin upstream a ramas neschimbat pentru a evita ruperea binding-urilor."
Write-Host "Deschide proiectul: vendor/wordcraft-android/apps/wordcraft-android/android"
