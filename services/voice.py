import requests
from config import ELEVENLABS_API_KEY
import os

VOICE_ID = "21m00Tcm4TlvDq8ikWAM"

def generate_voice(text, filename):
    url = f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE_ID}"

    headers = {
        "xi-api-key": ELEVENLABS_API_KEY,
        "Content-Type": "application/json"
    }

    data = {
        "text": text,
        "model_id": "eleven_multilingual_v2"
    }

    try:
        response = requests.post(url, headers=headers, json=data)

        if response.status_code != 200:
            print("⚠️ ElevenLabs failed → using fallback voice")
            fallback_voice(text, filename)
            return

        os.makedirs("outputs", exist_ok=True)

        with open(filename, "wb") as f:
            f.write(response.content)

        print(f"🔊 Voice saved: {filename}")

    except Exception as e:
        print("⚠️ Exception → using fallback voice")
        fallback_voice(text, filename)


# 🔥 FALLBACK (ALWAYS WORKS)
def fallback_voice(text, filename):
    try:
        import pyttsx3

        engine = pyttsx3.init()
        engine.save_to_file(text, filename)
        engine.runAndWait()

        print(f"🔊 Fallback voice saved: {filename}")

    except Exception as e:
        print("❌ Fallback also failed:", str(e))