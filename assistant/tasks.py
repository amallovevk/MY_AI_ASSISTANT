import webbrowser
import os

def handle_task(command):
    command = command.lower()

    if "open google" in command:
        webbrowser.open("https://google.com")
        return "Opening Google"

    elif "open youtube" in command:
        webbrowser.open("https://youtube.com")
        return "Opening YouTube"

    elif "open vscode" in command:
        os.system("code")
        return "Opening VS Code"

    return None
