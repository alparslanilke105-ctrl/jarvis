# JARVIS Android APK — v0.2

This is a Kivy Android project prepared for a cloud debug-APK build. It is **not an APK yet**.

## Included in v0.2
- Animated blue holographic interface with the ◆ emblem (no face/avatar).
- Home, chat, feature list, and privacy/settings screens.
- Free-first AI architecture labels: Qwen online API + small local model offline.
- Explicit status text so the app does not pretend an AI model is connected.
- Emergency-stop screen action.
- No microphone or camera permissions; no background listening.

## Not connected yet
The Qwen API, local inference runtime/model, speech recognition, text-to-speech, translation, navigation, weather, and security integrations are not implemented yet. Chat currently reports that the AI engine is not connected. This is intentional: no fake AI responses.

## Free-use policy
- GPT API is disabled.
- Paid API fallback is disabled.
- Qwen online API may only be enabled after checking the selected provider's current free quota and terms. A Qwen model name alone does not guarantee a free API.
- Offline model choice must be benchmarked on the Samsung Galaxy A21 (4 GB RAM). Do not assume a large Qwen model will fit.
- Never put a private API key directly in a public APK. A secure backend or a carefully designed user-provided credential flow is needed before enabling cloud inference.

## Build from an Android phone
1. Sign in to GitHub and create a repository named `jarvis-android`.
2. Upload the contents of this folder, including `.github/workflows/build.yml`.
3. Open the repository's **Actions** tab.
4. Run **Build JARVIS APK**.
5. When the run completes, download the `JARVIS-debug-apk` artifact.
6. Extract the artifact ZIP and install the APK. Android may ask permission to install apps from the browser/files app.

A debug APK is for testing. A signed release APK and Play Store publication are separate later steps.
