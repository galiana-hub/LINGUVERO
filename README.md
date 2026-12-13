<p align="center">
  <img src="docs/banner.svg" alt="LINGUVERO · Italian A1–C2 · Il Quaderno" width="900">
</p>

<p align="center">
  <a href="#"><img alt="Android 8+" src="https://img.shields.io/badge/Android-8%2B%20(API%2026)-3DDC84?logo=android&logoColor=white"></a>
  <a href="#"><img alt="Kotlin" src="https://img.shields.io/badge/Kotlin-Jetpack%20Compose-7F52FF?logo=kotlin&logoColor=white"></a>
  <a href="#"><img alt="Offline first" src="https://img.shields.io/badge/offline--first-yes-1E3B2A"></a>
  <a href="#"><img alt="License GPL-3.0" src="https://img.shields.io/badge/license-GPL--3.0-blue"></a>
  <a href="#"><img alt="Version 0.2.0" src="https://img.shields.io/badge/version-0.2.0-C06A4A"></a>
</p>

> **Learn Italian, live Italy.**
> Lessons that blend language, culture, reading, listening and conversation with an AI teacher that runs **on the phone itself**. No mandatory account, no subscriptions, no per-conversation credits, no ads.

---

## 📓 What is LINGUVERO?

LINGUVERO is a free Android app for learning Italian from A1 to C2. The course lives in versioned JSON files inside the APK, progress is stored in a local database, and the AI can run on the device or, if you choose, against an online service with **your own API key**.

- **No accounts**: nothing to sign up for.
- **No ads, no subscriptions.**
- **By default everything stays on the phone**: conversations do not leave it unless you enable online mode.
- **280 hours of curriculum planned**: A1 40 h · A2 50 h · B1 55 h · B2 60 h · C1 45 h · C2 30 h.

## ✨ What already works

- Interactive lessons: vocabulary, grammar, reading, listening with TTS, culture, exercises and review.
- Multiple-choice, fill-in-the-blank, translation and word-ordering exercises, with explanations.
- Local progress with Room: XP, streaks, daily missions, weekly challenges, badges and spaced repetition (SM-2).
- AI teacher with three modes: **Conversar** (chat), **Aprender** (learn) and **Traducir** (translate).
- Downloadable models on demand: **Qwen3 1.7B** (4 GB phones) and **Gemma 4 E2B** (6 GB+), both Apache 2.0.
- **Optional online AI** with your own key (OpenAI, Groq, Mistral, OpenRouter, Gemini-compatible…), with streamed replies.
- Interface in **Spanish, English, Portuguese, French, German, Arabic and Japanese**; lesson content stays in Italian.
- AI-free dictionary: tap a word in a lesson to see its meaning from the course.
- Onboarding with native and known languages: the app estimates your affinity with Italian and adapts the tutor.

## 🤖 The teacher

Giulia is the app's tutor. She has three personalities:

| Mode | What it is for |
|---|---|
| **Conversar** | Free chat, no lesson material. Answers in your language, may mix languages and switch when useful. Corrects in one line and keeps talking. |
| **Aprender** | Explains grammar in your language, with Italian examples and a short exercise at the end. |
| **Traducir** | Translation with nuance: register, context and alternatives. |

On-device, it uses whichever model fits your phone and routes by task: the fastest one for conversation, the most capable one for study. You can also show the model's **reasoning** separately from the answer, in grey italics.

### Models

The APK **does not ship the model**: it is downloaded the first time you ask for it, with progress, a Wi-Fi notice and resume support.

| Device | Recommended model | Size | Context |
|---|---|---:|---:|
| 4 GB | Qwen3 1.7B Q4_K_M | ~1.1 GB | 1024 |
| 6 GB+ | Gemma 4 E2B Q4_0 | ~2.8 GB | 2048 |

Both are **Apache 2.0**. You can import any compatible `.gguf` from Settings → Local teacher. Full comparison in [docs/MODEL_SELECTION.md](docs/MODEL_SELECTION.md).

## 🎨 Il Quaderno

The visual identity is an Italian editorial notebook: forest green, ivory and terracotta; serif titles (Lora), Inter for body text and JetBrains Mono for labels. No chat bubbles or childish mascots: correspondence between **YOU** and **GIULIA**, stamps, margin rules and numbered chapters.

## 📲 Requirements

- Android 8.0 (API 26) or newer.
- 4 GB of RAM as the minimum target; the app warns if the device is below it.
- Storage for the model if you want the tutor (~1.1 to ~2.8 GB).

## 🛠️ Build

```powershell
# Requirements: JDK 17, Android SDK (platform 36, build-tools 36)
$env:JAVA_HOME = "C:\Program Files\Eclipse Adoptium\jdk-17.0.21.10002-hotspot"
$env:ANDROID_HOME = "$env:LOCALAPPDATA\Android\Sdk"
.\gradlew.bat assembleDebug
```

The debug APK lands in `app/build/outputs/apk/debug/app-debug.apk`.

Checks:

```powershell
python scripts/generate_strings.py
.\gradlew.bat testDebugUnitTest
.\gradlew.bat lintDebug
python scripts/validate_content.py
```

## 📁 Structure

```
app/src/main/java/com/linguvero/app/
  ai/          model catalog and download, local and online tutor
  data/        JSON content, Room, DataStore
  domain/      lessons, review, gamification, prompts, language rules
  download/    background model download
  ui/          Compose screens, theme, navigation, localization
  assets/content/italian/   versioned course JSON
scripts/       translations generator and content validator
docs/          design, architecture, curriculum, distribution, performance
```

## 🗺️ Roadmap

- [x] Working Android foundation (Kotlin + Compose)
- [x] Tutor with three modes and downloadable models
- [x] Optional online AI with your own key
- [x] AI-free dictionary and seven interface languages
- [x] A1 units 1 and 2 (8 lessons, 210 minutes)
- [ ] Finish A1 and start A2
- [ ] Native audio and pronunciation assessment
- [ ] Real-device testing on 4 GB and 6 GB phones
- [ ] Release keystore and signed APK on GitHub Releases
- [ ] Native review of interface translations

## 🤝 Contributing

Ideas, bugs or a lesson you want to write? Open an issue or a pull request. Before submitting changes, run the tests, the validator and lint. Guidelines are in [CONTRIBUTING.md](CONTRIBUTING.md).

## 📄 Licenses

- LINGUVERO code: **GPL-3.0** ([LICENSE](LICENSE)).
- Learning content: **CC BY-SA 4.0**.
- llama-kotlin-android and llama.cpp: MIT.
- Qwen3 and Gemma 4 models: Apache 2.0.
- Typefaces (Lora, Inter, JetBrains Mono): SIL OFL 1.1.

Full texts are in `app/src/main/assets/licenses/` and notices in [NOTICE.md](NOTICE.md).

## 📚 Documentation

[Product](docs/PRODUCT.md) · [Design](docs/DESIGN.md) · [Architecture](docs/ARCHITECTURE.md) · [Curriculum](docs/CURRICULUM.md) · [Content format](docs/CONTENT_FORMAT.md) · [Distribution](docs/DISTRIBUTION.md) · [Performance](docs/PERFORMANCE.md) · [Privacy](PRIVACY.md)

---

<p align="center"><em>Piano piano si va lontano.</em></p>
