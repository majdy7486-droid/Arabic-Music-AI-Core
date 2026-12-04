# Android Studio Setup

1. Install a current stable Android Studio and the Android SDK platform/build tools recommended by that Studio release.
2. Open the repository's `android/` directory as a Gradle project.
3. Use a compatible JDK (Android Studio's bundled JBR is recommended).
4. Allow Gradle to sync and install Android Gradle Plugin dependencies.
5. Set SDK location via Android Studio or `ANDROID_HOME`; do not commit local SDK paths or secrets.
6. Select the `app` configuration and launch on an emulator or device.

The starter uses Kotlin, Compose, Material 3, and an RTL Arabic screen. A Gradle wrapper JAR is not included yet, and no build/device verification has been performed. Add wrapper files using a trusted local Gradle installation, review them, then follow BUILD_APK.md.
