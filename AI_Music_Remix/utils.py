import librosa
import soundfile as sf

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

def save_audio(audio, sr, path):
    sf.write(path, audio, sr)
