
from ai import get_ai_response
from handtrack import check_virtual_touch
from dashboard import start_dashboard
import speech_recognition as sr
import pyttsx3
import threading

engine = pyttsx3.init()

def speak(text):
    print(f"🤖 JARVIS: {text}")
    engine.say(text)
    engine.runAndWait()

def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎤 Listening...")
        audio = r.listen(source)
    return r.recognize_google(audio)

def voice_loop():
    while True:
        try:
            query = listen().lower()
            print(f"👂 Heard: {query}")

            if "open dashboard" in query:
                speak("Opening dashboard.")
                start_dashboard()
            elif "exit" in query:
                speak("Shutting down.")
                break
            else:
                response = get_ai_response(query)
                speak(response)

        except Exception as e:
            print("❌ Error:", e)
            speak("Sorry, I didn't catch that.")

if __name__ == "__main__":
    threading.Thread(target=check_virtual_touch, daemon=True).start()
    voice_loop()
