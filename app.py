import io, time, requests, soundfile as sf, streamlit as st

# ── Load dark theme from style.css ───────────────────────────────────────────
st.set_page_config(page_title="AI Storyteller · Higgs v3", page_icon="🎙️", layout="centered")
st.markdown(f"<style>{open('style.css').read()}</style>", unsafe_allow_html=True)

# ── Story templates with Higgs v3 control tags ────────────────────────────────
TEMPLATES = {
    "🐉 Fantasy Adventure": (
        "<|emotion:awe|>In the ancient realm of Eldoria, a young warrior stood at the edge of the Void. "
        "<|emotion:determination|>He gripped his enchanted blade. "
        "<|sfx:laughter|>Haha! <|emotion:enthusiasm|>With a mighty roar, he leaped into the unknown!"
    ),
    "🔪 Suspense Thriller": (
        "<|style:whispering|><|emotion:fear|>The footsteps grew closer. "
        "She pressed against the cold wall, barely breathing. "
        "<|prosody:speed_slow|>She could hear him... searching. "
        "<|prosody:long_pause|><|emotion:helplessness|>There was nowhere left to run."
    ),
    "✨ Kids Fairytale": (
        "<|emotion:contentment|>Once upon a time, a tiny dragon named Pip sneezed glitter instead of fire. "
        "<|sfx:laughter|>Haha! <|emotion:enthusiasm|>One day he met a lost princess. "
        "\"I'll help you!\" Pip cried. <|style:singing|>And together they sang through the magical forest!"
    ),
    "✍️ Custom Story": "",
}

# ── Config ────────────────────────────────────────────────────────────────────
SERVER = "http://localhost:8000/v1/audio/speech"

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("### ⚙️ Server URL")
    server = st.text_input("", SERVER, label_visibility="collapsed")

    try:
        requests.get(server.replace("/v1/audio/speech", "/health"), timeout=2)
        st.success("🟢 Server Online")
    except:
        pass

    st.markdown("---")
    st.markdown("### 🏷️ Tag Cheatsheet")
    st.markdown("`<|emotion:awe|>` `<|emotion:fear|>` `<|emotion:enthusiasm|>`")
    st.markdown("`<|style:whispering|>` `<|style:singing|>`")
    st.markdown("`<|sfx:laughter|>Haha` `<|sfx:sigh|>Ugh`")
    st.markdown("`<|prosody:speed_slow|>` `<|prosody:long_pause|>`")

# ── Main UI ───────────────────────────────────────────────────────────────────
st.markdown("# 🎙️ Generative AI Storyteller")
st.caption("Powered by **Higgs Audio v3** · Emotion · SFX · Voice Control")

template = st.selectbox("Story Template", list(TEMPLATES.keys()))
story    = st.text_area("Script", value=TEMPLATES[template], height=200,
                        placeholder="Write your story and inject Higgs v3 tags…",
                        label_visibility="collapsed")

# ── Generate ──────────────────────────────────────────────────────────────────
if st.button("🎬 Generate Story Audio"):
    if not story.strip():
        st.warning("Please enter a story first.")
        st.stop()

    with st.spinner("✨ Generating audio…"):
        t0 = time.time()
        try:
            response = requests.post(server, timeout=180, json={
                "input":          story,
                "temperature":    0.8,
                "top_k":          50,
                "max_new_tokens": 1024,
            })
            response.raise_for_status()

            audio_bytes = response.content
            data, sample_rate = sf.read(io.BytesIO(audio_bytes))
            duration = len(data) / sample_rate

            st.success(f"✅ Done in {time.time()-t0:.1f}s · {duration:.1f}s of audio")
            st.audio(audio_bytes, format="audio/wav")
            st.download_button("💾 Download WAV", audio_bytes, "story.wav", "audio/wav")

        except requests.exceptions.ConnectionError:
            st.error("❌ Server offline. Start the model server and try again.")

        except requests.exceptions.Timeout:
            st.error("⏱️ Request timed out. Try shorter text or fewer tokens.")

        except Exception as e:
            st.error(f"❌ Error: {e}")

st.markdown("---")
st.caption("Higgs Audio v3 · Boson AI · Non-Commercial Use")
