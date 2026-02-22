from gtts import gTTS
import os

def generate_audio(text):

    if not os.path.exists("outputs"):
        os.makedirs("outputs")

    audio_path = "outputs/story_audio.mp3"

    tts = gTTS(text=text, lang="en")
    tts.save(audio_path)

    return audio_path