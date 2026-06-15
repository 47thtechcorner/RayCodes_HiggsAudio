<div align="center">
  <a href="https://youtu.be/CZMSZj3EbC0">
    <img src="https://img.youtube.com/vi/CZMSZj3EbC0/0.jpg" alt="Higgs Audio v3 TTS: This Ultra-Realistic Voice AI Silenced Everyone - Run Locally">
  </a>
  <h3>📺 <a href="https://youtu.be/CZMSZj3EbC0">Watch the full tutorial on YouTube</a></h3>
</div>

# 🎙️ Generative AI Storyteller - Powered by Higgs Audio v3 TTS

<div align="center">

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.35%2B-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Higgs Audio](https://img.shields.io/badge/Higgs%20Audio-v3%20TTS-7C3AED?style=for-the-badge&logo=soundcloud&logoColor=white)
![License](https://img.shields.io/badge/License-Non--Commercial-F59E0B?style=for-the-badge)

**An elegant, interactive AI storytelling app powered by [Boson AI's Higgs Audio v3](https://huggingface.co/bosonai/higgs-audio-v3-tts-4b) - the state-of-the-art open-weights TTS model with expressive emotions, sound effects, voice cloning, and 100+ language support.**

[Demo](#demo) · [Setup](#setup) · [Usage](#usage) · [Use Cases](#use-cases) · [Roadmap](#roadmap)

</div>

---

## ✨ Key Features

- 🎭 **Expressive Emotions** - Inject `<|emotion:fear|>`, `<|emotion:awe|>`, `<|emotion:enthusiasm|>` and 19 more inline
- 🔊 **Sound Effects** - Native `<|sfx:laughter|>`, `<|sfx:sigh|>`, `<|sfx:sneeze|>` and more
- 🎙️ **Style Control** - Switch between `<|style:whispering|>`, `<|style:shouting|>`, `<|style:singing|>`
- ⚡ **Prosody Control** - Speed, pitch, pauses: `<|prosody:speed_slow|>`, `<|prosody:pitch_high|>`
- 🌍 **100+ Languages** - Single-digit WER/CER across 85+ production-quality languages
- 🔁 **Zero-Shot Voice Cloning** - Supply a reference WAV to replicate any voice

---

## 🧱 Tech Stack

| Component | Technology |
|-----------|-----------|
| **Language** | Python 3.10+ |
| **UI Framework** | Streamlit ≥ 1.35 |
| **Model Server** | SGLang-Omni (Docker) |
| **HTTP Client** | `requests` |
| **Audio I/O** | `soundfile`, `numpy` |
| **Model** | `Reza2kn/Higgs-Audio-v3-TTS-4bit-AWQ` (4-bit AWQ, ~2.5 GB) |

---

## 📁 File Map

```
Higgs Audio/
├── app.py               ← Core Streamlit application (single file, ~120 lines)
├── requirements.txt     ← Python dependencies (pip installable)
├── README.md            ← This file
└── output.wav           ← Auto-generated on each synthesis run (gitignored)
```

### `app.py`
The single-file Streamlit frontend. Handles:
- Dark Obsidian-themed UI with custom CSS
- 3 premade story templates with Higgs v3 inline tags
- Manual text area for custom scripts
- Generation parameter controls (temperature, top-K, max tokens)
- HTTP POST to SGLang-Omni server at `http://localhost:8000/v1/audio/speech`
- In-browser WAV playback + one-click download

### `requirements.txt`
Minimal Python dependencies. The heavy model computation runs inside Docker (SGLang-Omni), so no GPU drivers or ML frameworks are needed in the Python environment.

---

## 🚀 Setup

### Prerequisites

- Windows 10/11 with PowerShell 5.1+
- Python 3.10+ ([download](https://www.python.org/downloads/))
- Docker Desktop for Windows ([download](https://www.docker.com/products/docker-desktop/)) with GPU support enabled
- NVIDIA GPU with ≥ 4GB VRAM + NVIDIA Container Toolkit

### Step 1 - Install Python Dependencies

```powershell
pip install -r requirements.txt
```

### Step 2 - Download the 4-bit AWQ Model

Install the HuggingFace CLI and download the quantized model directly (no account or token required):

```powershell
pip install huggingface_hub
huggingface-cli download Reza2kn/Higgs-Audio-v3-TTS-4bit-AWQ --local-dir .\model
```

> The model is ~2.5 GB. Downloads once and caches in the `model\` folder.

### Step 3 - Run the Streamlit App

Open a **new** PowerShell terminal:

```powershell
streamlit run app.py
```

The app opens automatically at **http://localhost:8501**

---

## 🎮 Usage

1. **Select a template** from the dropdown (Fantasy, Thriller, or Kids Story)
2. **Edit or write** your own story using Higgs v3 inline tags
3. **Adjust** temperature, top-K, and max tokens as desired
4. Click **🎬 Generate Story Audio**
5. **Listen** in the browser player or **download** the WAV file

### Higgs v3 Tag Quick Reference

```
Emotions:    <|emotion:enthusiasm|>  <|emotion:fear|>  <|emotion:awe|>  <|emotion:sadness|>
Style:       <|style:whispering|>    <|style:shouting|>  <|style:singing|>
Sound FX:    <|sfx:laughter|>Haha    <|sfx:sigh|>Ugh    <|sfx:sneeze|>Achoo
Prosody:     <|prosody:speed_slow|>  <|prosody:pitch_high|>  <|prosody:long_pause|>
```

> 💡 **Tip:** Place emotion/style tokens at the **start** of the text. Place `<|sfx:...|>` and pause tokens **inline** exactly where they fire.

---

## 🎯 Use Cases

| # | Use Case | Description |
|---|----------|-------------|
| 1 | **🎮 Expressive Video Game NPC Dialogues** | Generate dynamic, emotionally reactive NPC speech at runtime. Each dialogue line adapts tone based on in-game state - fear during combat, joy at victory, confusion when lost. |
| 2 | **📚 Immersive Audiobooks** | Convert long-form written chapters into multi-voice narrated audio with automatic emotion pacing, dramatic pauses, and sound effects that match the text mood. |
| 3 | **🧘 AI Meditation Guides** | Produce calm, slow-paced meditation scripts with whispering style, low pitch, and long pauses for breathing cues - fully customizable per session. |
| 4 | **📞 Real-Time Interactive Voice Response (IVR)** | Power voice menus and AI call center responses with warm, natural-sounding speech rather than robotic TTS - switchable per brand persona. |
| 5 | **🧒 Dynamic Kids Storyboards** | Create interactive bedtime stories where children hear characters laugh, gasp, sneeze, and sing - with the narration adapting to chosen story paths in real time. |

---

## 🔭 Future Expansion Ideas

| # | Idea | Description |
|---|------|-------------|
| 1 | **🎵 Automated Ambient Background Music Mixdown** | Analyse story mood and auto-select/mix royalty-free background music from a library, fading in/out with the narrative arc using `pydub`. |
| 2 | **📝 Visual Subtitle Tracking** | Sync generated audio with word-level timestamps (via Whisper forced-alignment) and render scrolling karaoke-style subtitles in the browser. |
| 3 | **👥 Live Multi-Character Speaker Diarization** | Assign distinct Higgs voice clones to named characters. Parse `Character: "dialogue"` format and stitch per-character audio into a single multi-voice scene render. |
| 4 | **⚡ Local Model Quantization with AWQ** | Integrate the `Reza2kn/Higgs-Audio-v3-TTS-4bit-AWQ` 4-bit model for direct local inference without Docker - targeting ≥ 4GB VRAM consumer GPUs via AutoAWQ. |
| 5 | **🧠 Sentence-Level Emotion Auto-Generation via LLM Layer** | Pass story text through a small LLM (e.g., `Qwen2.5-3B`) to automatically predict and inject the optimal Higgs emotion/style/sfx tags before TTS synthesis - zero manual tagging required. |

---

## 📜 License

The underlying model (`bosonai/higgs-audio-v3-tts-4b`) is released under the **Boson Higgs Audio v3 Research and Non-Commercial License**.  
This application code is MIT licensed.  
**Commercial deployment** of the model requires a separate license from Boson AI.

---

<div align="center">
Built with ❤️ using <a href="https://huggingface.co/bosonai/higgs-audio-v3-tts-4b">Higgs Audio v3</a> by Boson AI
</div>

---

<!-- SEO Keywords -->
<!--
higgs audio v3, higgs audio tts, boson ai tts, open source tts, text to speech ai, 
local tts model, voice cloning ai, ai voice synthesis, sglang tts, streamlit tts app,
expressive tts, emotion tts, multilingual tts, 100 language tts, zero shot voice cloning,
higgs audio streamlit, ai storyteller, tts 4b model, awq quantization tts, 
run tts locally, offline tts, open weights tts, bosonai higgs, higgs audio v3 tutorial,
generative ai voice, ai voice generator, neural tts, speech synthesis ai
-->
