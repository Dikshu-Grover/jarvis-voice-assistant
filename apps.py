import os
from config import APPS
from voice import speak


def open_app(command):
    for keyword, app_name in APPS.items():

        if keyword in command:

            speak(f"Opening {app_name}")

            os.system(
                f'open -a "{app_name}"'
            )

            return True

    return False