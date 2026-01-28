import streamlit as st
import librosa
import soundfile as sf
import os

st.set_page_config(page_title="AI Music Remix & Mood Generator")

st.title("🎵 AI Music Remix & Mood Generator")

# ---------------- MOOD FUNCTION ----------------
def apply_mood(audio, sr, mood):
    if mood == "Happy":
        audio = librosa.effects.time_stretch(audio, rate=1.2)
        audio = librosa.effects.pitch_shift(audio, sr=sr, n_steps=2)

    elif mood == "Sad":
        audio = librosa.effects.time_stretch(audio, rate=0.8)
        audio = librosa.effects.pitch_shift(audio, sr=sr, n_steps=-2)

    elif mood == "Calm":
        audio = librosa.effects.time_stretch(audio, rate=0.9)

    elif mood == "Energetic":
        audio = librosa.effects.time_stretch(audio, rate=1.4)
        audio = librosa.effects.pitch_shift(audio, sr=sr, n_steps=3)

    return audio

# ---------------- UI ----------------
mood = st.selectbox(
    "Select Mood",
    ["Happy", "Sad", "Calm", "Energetic"]
)

use_sample = st.checkbox("Use Sample Song")

audio = None
sr = None

if use_sample:
    sample_path = "sample_audio/demo_song.mp3"
    if os.path.exists(sample_path):
        audio, sr = librosa.load(sample_path, sr=None)
        st.audio(sample_path)
    else:
        st.error("Sample song not found!")

else:
    uploaded_file = st.file_uploader(
        "Upload Audio File (.wav or .mp3)",
        type=["wav", "mp3"]
    )

    if uploaded_file:
        audio, sr = librosa.load(uploaded_file, sr=None)
        st.audio(uploaded_file)

# ---------------- PROCESS ----------------
if st.button("Generate Remix"):
    if audio is None:
        st.warning("Please upload a song or select sample song.")
    else:
        remixed_audio = apply_mood(audio, sr, mood)

        os.makedirs("output", exist_ok=True)
        output_path = "output/remixed_music.wav"

        sf.write(output_path, remixed_audio, sr)

        st.success("Music Generated Successfully 🎉")
        st.audio(output_path)

        with open(output_path, "rb") as f:
            st.download_button(
                "Download Music",
                f,
                file_name="AI_Remixed_Music.wav"
            )
