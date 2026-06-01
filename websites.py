import webbrowser
from config import WEBSITES
from voice import speak


def open_website(command):

    for keyword, url in WEBSITES.items():

        if keyword in command:

            speak(f"Opening {keyword}")

            webbrowser.open(url)

            return True

    return False