# Android App Notes

## What was added

This project now includes a starter Android app in:

`android/`

It is a native Android wrapper app that loads the website inside a `WebView`.

## Why this is the best current path

For this project, the most practical mobile strategy is:

1. build and maintain the website first
2. make the website app-like with PWA support
3. provide an Android wrapper app for mobile installation

This keeps the content system simple while still giving you a real mobile app path.

## Important limitation right now

An APK file has **not** been generated yet.

Reason:

- this machine does not currently have Java
- it does not have Gradle
- it does not have Android SDK / build tools
- without those, an APK cannot be compiled here

## What is already ready

- Android project structure
- Gradle project files
- Kotlin `MainActivity`
- WebView-based mobile shell
- retry state if the website is unreachable
- configurable website URL in `strings.xml`

## File to update after public deployment

When the website gets a real public URL, update:

`android/app/src/main/res/values/strings.xml`

Change:

`app_base_url`

to your actual deployed URL, for example:

`https://student-opportunity-hub.onrender.com`

## How to generate the APK later

### Option 1: Android Studio

1. Open the `android/` folder in Android Studio
2. Let Gradle sync
3. Update `app_base_url`
4. Build:
   `Build > Build Bundle(s) / APK(s) > Build APK(s)`

### Option 2: command line

After installing JDK and Android SDK:

```powershell
cd android
.\gradlew.bat assembleDebug
```

The output APK would be under a path like:

`android/app/build/outputs/apk/debug/`

## Recommendation

Do not build the APK until the website has a real public URL.

Otherwise the app will open but will not be useful on a phone outside your local computer network.
