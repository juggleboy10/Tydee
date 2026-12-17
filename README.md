# Tydee
Open Tydee.html in a browser with JavaScript and speech synthesis. Download it first if a file preview blocks scripting. Try No photo for a quick round. Voice playback depends on browser support. Tap Hear again if speech is blocked.

## Android
Open the extracted root in Android Studio with JDK 17, SDK 35 and local Gradle 8.9. Sync and run on Android 8 or newer. Alternatively run gradle assembleDebug from the root. The debug APK lands in app/build/outputs/apk/debug/. A GitHub Actions workflow is included for a repository with these files at its root. Each fresh CI debug key may require uninstalling the previous build, which erases local progress.

The app uses a local WebView, camera preview or document picker and US English system speech. Camera previews are low resolution. Some gallery images may need rotation before import. The current photo is saved locally with the round until you finish and clear it. No internet permission is requested. System speech settings may use network voices. The app ranks nine patches by horizontal contrast. Patterns can distract it. Choose the area yourself and specify the easy task category. It cannot recognize or verify individual items. Points are self-reported.

## Optional Southern voice
No clips are bundled. For a paid build-time generation pass, install Python 3.11 and run python -m pip install "websockets>=15". Set OPENAI_API_KEY in your shell environment only. Run python voice.py --sample and listen to the first WAV. Adjust the direction and remove the sample if needed. Run python voice.py to generate remaining lines. Only fixed coaching scripts go to the API. Review each recording against lines.json before building. Delete any bad clip to fall back to system speech. The generator requires Realtime model access and has not been live-tested. You can also replace those WAVs with your own recordings. The browser edition always uses system speech.

## Development
Edit Tydee.html and copy it to app/src/main/assets/index.html. Run node check.cjs for simulated session tests and to refresh lines.json. Test camera return, voice interruptions, on-device storage, rotation and layout on a phone before distribution.
Sequence inspired by Dana K. White's five steps, https://www.aslobcomesclean.com/wp-content/uploads/2018/03/DASL-5-Steps-to-Working-Through-Mess.pdf . Independent prototype.
