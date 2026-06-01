import pyttsx3
import random

engine = pyttsx3.init()

engine.setProperty("rate", 165)
engine.setProperty("volume", 1.0)

try:
    engine.setProperty(
        "voice",
        "com.apple.speech.synthesis.voice.Alex"
    )
except Exception:
    pass


def speak(text):
    print(f"Jarvis: {text}")
    engine.say(text)
    engine.runAndWait()


def acknowledge():
    responses = [
        "Sure.",
        "Got it.",
        "Absolutely.",
        "Working on it.",
        "Right away.",
    ]

    speak(random.choice(responses))