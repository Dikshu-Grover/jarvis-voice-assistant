from datetime import datetime
import webbrowser

from voice import speak


def tell_time():
    current_time = datetime.now().strftime("%I:%M %p")
    speak(f"The time is {current_time}")


def tell_date():
    today = datetime.now().strftime("%B %d, %Y")
    speak(f"Today is {today}")


def google_search(command):

    query = (
        command.replace("search", "")
        .replace("google", "")
        .strip()
    )

    if query:

        speak(f"Searching Google for {query}")

        webbrowser.open(
            f"https://www.google.com/search?q={query}"
        )

        return True

    return False


def basic_chat(command):

    greetings = [
        "hello",
        "hi",
        "hey",
        "jarvis"
    ]

    if any(word in command for word in greetings):

        speak(
            "Hello Dikshu! How can I help you today?"
        )

        return True

    return False