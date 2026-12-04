# Test and build status

A repository file-writing action can add and update source files, but it cannot execute Python, Gradle, Android SDK, pytest, or ADB commands. Therefore, this repository must not claim that tests pass or that an APK exists until an execution environment runs and records those operations.
