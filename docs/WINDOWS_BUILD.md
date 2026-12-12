# Windows Android build (WordRust debug APK)

This procedure prepares the pinned WordCraft engine with the WordRust application ID, branding and Romanian start-screen overlay, then builds a debug APK. It is a development build, not a signed production release.

## 1. Checkout

From PowerShell:

```powershell
git clone --recurse-submodules https://github.com/omisonic3-web/WordRust.git
cd WordRust
git submodule status
```

If already cloned:

```powershell
git submodule update --init --recursive
```

The submodule must resolve to the commit recorded in `docs/WORDCRAFT_INTEGRATION.md`.

## 2. Install prerequisites

Install Android Studio with the embedded JDK 21, plus Python 3 (available as `python` or the Windows launcher `py -3`).

In Android Studio > SDK Manager, install:

- Android SDK Platform 36.
- Android SDK Build-Tools (latest compatible version).
- NDK (Side by side) **29.0.14206865**.
- Android SDK Command-line Tools (latest).

The app uses minSdk 29 (Android 10) and targetSdk 36. The preparation script applies compileSdk 36, Kotlin 2.4.20 and Compose BOM 2026.06.00 for a reproducible local build with AGP 9.2.1.

## 3. Rust toolchain

Install rustup for Windows, then run in PowerShell from the WordRust root:

```powershell
rustup toolchain install 1.99.0
rustup default 1.99.0
rustup target add aarch64-linux-android x86_64-linux-android
cargo install cargo-ndk --version 4.1.2 --locked
```

The workspace declares a Rust 1.95 minimum, while the pinned repository's `rust-toolchain.toml` selects 1.99.0. Use the pinned toolchain for reproducible builds.

## 4. Apply WordRust setup and build the ARM64 debug APK

From the WordRust repository root, run:

```powershell
.\scripts\prepare-wordrust.ps1
```

The script applies the WordRust package identity, app label, Romanian “Open with” label, local Android toolchain compatibility overrides and Romanian start-screen translations. It changes only the checked-out submodule working tree; it does not rewrite the pinned upstream commit. Python 3 is required for the Romanian UI overlay.

Then build:

```powershell
cd vendor/wordcraft-android/apps/wordcraft-android/android
.\gradlew.bat assembleDebug "-Pwordcraft.abis=arm64-v8a" --no-daemon
```

APK output:

`app/build/outputs/apk/debug/app-debug.apk`

For an x86_64 emulator build:

```powershell
.\gradlew.bat assembleDebug "-Pwordcraft.abis=x86_64" --no-daemon
```

## 5. If Gradle cannot find the Android SDK

Set `ANDROID_HOME` to the SDK directory shown in Android Studio > SDK Manager, or create a local `local.properties` file in the Android Gradle project with:

```properties
sdk.dir=C\:\\Users\\YOUR_USER\\AppData\\Local\\Android\\Sdk
```

Do not commit `local.properties`.

## Validation boundary

GitHub Actions builds the branded debug APK for ARM64 and x86_64 and runs the Android unit-test task. A successful build does not by itself prove DOCX round-trip fidelity, Romanian spell-checking or production readiness. Those require dedicated regression fixtures and device validation.
