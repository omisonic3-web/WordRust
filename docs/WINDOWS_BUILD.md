# Windows Android build (baseline validation)

This procedure builds the pinned upstream Android baseline from a WordRust checkout. It is a technical validation build; the APK still identifies itself as **WordCraft**, not WordRust. Do not publish it as a WordRust release.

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

## 2. Android Studio SDK

Install Android Studio with the embedded JDK 21, then open SDK Manager and install:

- Android SDK Platform 37 (the app's compileSdk).
- Android SDK Build-Tools (latest compatible version).
- NDK (Side by side) **29.0.14206865**.
- Android SDK Command-line Tools (latest).

The upstream app sets minSdk 29 (Android 10) and targetSdk 36.

## 3. Rust toolchain

Install rustup for Windows, then run in PowerShell from the WordRust root:

```powershell
rustup toolchain install 1.99.0
rustup default 1.99.0
rustup target add aarch64-linux-android x86_64-linux-android
cargo install cargo-ndk --version 4.1.2 --locked
```

The workspace declares a Rust 1.95 minimum, while the pinned repository's `rust-toolchain.toml` selects 1.99.0. Use the pinned toolchain for reproducible builds.

## 4. Build the ARM64 debug APK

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

A successful build confirms that the pinned engine and upstream Android shell compile on the machine. It does not yet validate WordRust branding, Romanian localization/proofing, or WordRust-specific DOCX round trips. Those remain separate milestones.
