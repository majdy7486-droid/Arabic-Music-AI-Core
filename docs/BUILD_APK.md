# Build APK

The repository does not currently contain a verified APK. Build locally after Android Studio sync:

```bash
cd android
./gradlew assembleDebug
```

On Windows use `gradlew.bat assembleDebug`. Expected debug artifact, if the build succeeds: `android/app/build/outputs/apk/debug/app-debug.apk`.

Verify the file exists, inspect its package/signature with Android SDK tools, install it on an emulator/device with `adb install -r`, and launch it. Record SDK, Gradle, device/API level, command, exit status, APK size, and SHA-256 in `BUILD_VERIFICATION.md`. Do not report a build, install, or device test until performed. Release signing must use an external protected keystore; see RELEASE_SIGNING.md.
