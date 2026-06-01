import speech_recognition as sr


def listen():
    recognizer = sr.Recognizer()

    recognizer.pause_threshold = 2.5
    recognizer.energy_threshold = 250

    with sr.Microphone() as source:
        print("\nListening...")

        recognizer.adjust_for_ambient_noise(
            source,
            duration=1
        )

        try:
            audio = recognizer.listen(source)

            print("Processing...")

            command = recognizer.recognize_google(audio)

            command = command.lower()

            print(f"You: {command}")

            return command

        except Exception:
            return ""