import speech_recognition as sr
import google.generativeai as genai
from gtts import gTTS
import playsound
import os
import pyaudio

# ---------- CONFIG ----------
API_KEY = "AIzaSyCZAi-x1qESUHFJQ2gxf1m8nEmSlEUEjk8"  # Replace with your Gemini API key
genai.configure(api_key=API_KEY)
model = genai.GenerativeModel("gemini-1.5-flash")

AI_NAME = "ROHIT"

# ---------- SPEECH TO TEXT ----------
def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎤 Speak something...")
        audio = recognizer.listen(source)

    try:
        text = recognizer.recognize_google(audio)  # Uses Google Speech API
        print(f"📝 You said: {text}")
        return text
    except sr.UnknownValueError:
        print("⚠️ Could not understand audio.")
        return None
    except sr.RequestError:
        print("⚠️ Speech recognition service unavailable.")
        return None

# ---------- GEMINI RESPONSE ----------
def get_response(prompt):
    response = model.generate_content(prompt)
    return response.text

# ---------- TEXT TO SPEECH ----------
def speak(text):
    tts = gTTS(text=text, lang="en")
    filename = "response.mp3"
    tts.save(filename)
    playsound.playsound(filename)
    os.remove(filename)

# ---------- MAIN LOOP ----------
if __name__ == "__main__":
    print(f"🤖 Hello! I am {AI_NAME}, your AI assistant. Say 'stop' to exit.")
    
    while True:
        user_text = listen()
        if user_text:
            if "stop" in user_text.lower():
                print(f"👋 {AI_NAME}: Goodbye! Have a great day.")
                speak(f"Goodbye! Have a great day.")
                break

            ai_response = get_response(user_text)
            print(f"🤖 {AI_NAME}: {ai_response}")
            speak(f"{AI_NAME} says: {ai_response}")
