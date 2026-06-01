from datetime import datetime

from listener import listen
from voice import speak
from commands import (
    tell_date,
    tell_time,
    google_search,
    basic_chat
)
from apps import open_app
from websites import open_website


def startup():

    hour = datetime.now().hour

    if hour < 12:
        greeting = "Good morning"
    elif hour < 18:
        greeting = "Good afternoon"
    else:
        greeting = "Good evening"

    speak(
        f"{greeting} Dikshu. "
        "Jarvis is online and ready."
    )


def main():

    startup()

    while True:

        command = listen()

        if not command:
            continue

        if any(
            word in command
            for word in [
                "exit",
                "bye",
                "goodbye",
                "stop"
            ]
        ):
            speak("Goodbye Dikshu")
            break

        elif "time" in command:
            tell_time()

        elif "date" in command:
            tell_date()

        elif "search" in command:
            google_search(command)

        elif any(
            word in command
            for word in [
                "open",
                "launch",
                "start"
            ]
        ):

            if not open_app(command):
                if not open_website(command):
                    speak(
                        "I couldn't find that."
                    )

        elif open_website(command):
            pass

        else:

            if not basic_chat(command):
                speak(
                    "I don't have that capability yet."
                )


if __name__ == "__main__":
    main()