# Release Signing

Never commit a keystore, passwords, signing properties, or service credentials. Configure signing in a private CI secret store or local untracked environment/properties file. Restrict keystore access and back it up securely. Validate the final APK certificate and package identity before distribution. The debug starter is not a release-signed artifact; Play Store AAB/release configuration remains unimplemented.
