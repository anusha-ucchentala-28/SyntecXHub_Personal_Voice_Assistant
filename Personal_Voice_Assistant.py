import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import os
import subprocess
import sys

# Initialize the text-to-speech engine
engine = pyttsx3.init()

def speak(text):
    """Convert text to speech."""
    engine.say(text)
    engine.runAndWait()

def listen():
    """Listen for user command using speech recognition."""
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        speak("Listening for your command.")
        try:
            audio = recognizer.listen(source, timeout=5)
            command = recognizer.recognize_google(audio).lower()
            print(f"You said: {command}")
            return command
        except sr.UnknownValueError:
            speak("Sorry, I didn't understand that. Please try again.")
            return None
        except sr.RequestError:
            speak("Sorry, speech recognition service is unavailable.")
            return None
        except Exception as e:
            speak("An error occurred while listening.")
            print(f"Error: {e}")
            return None

def open_app(app_name):
    """Open an application."""
    try:
        if sys.platform == "win32":
            os.startfile(app_name)
        else:
            subprocess.call([app_name])
        speak(f"Opening {app_name}")
    except FileNotFoundError:
        speak(f"Sorry, I couldn't find the application {app_name}")
    except Exception as e:
        speak("An error occurred while opening the application.")
        print(f"Error: {e}")

def search_web(query):
    """Search the web using default browser."""
    try:
        url = f"https://www.google.com/search?q={query}"
        webbrowser.open(url)
        speak(f"Searching the web for {query}")
    except Exception as e:
        speak("An error occurred while searching the web.")
        print(f"Error: {e}")

def tell_time():
    """Tell the current time."""
    try:
        now = datetime.datetime.now()
        time_str = now.strftime("%I:%M %p")
        speak(f"The current time is {time_str}")
    except Exception as e:
        speak("An error occurred while getting the time.")
        print(f"Error: {e}")

def list_commands():
    """List available commands."""
    commands = """
    Available commands:
    - Open [app name], e.g., Open Notepad
    - Search [query], e.g., Search Python tutorials
    - What time is it? or Tell me the time
    - List commands
    - Exit or Quit
    """
    print(commands)
    speak("Here are the available commands." + commands)

# Command mapping
command_actions = {
    "open": open_app,
    "search": search_web,
    "time": tell_time,
    "commands": list_commands,
}

def process_command(command):
    """Process the user command and execute the corresponding action."""
    if command is None:
        return

    if "open" in command:
        app_name = command.replace("open", "").strip()
        open_app(app_name)
    elif "search" in command:
        query = command.replace("search", "").strip()
        search_web(query)
    elif "time" in command or "what time" in command:
        tell_time()
    elif "list commands" in command or "commands" in command:
        list_commands()
    elif "exit" in command or "quit" in command:
        speak("Goodbye!")
        sys.exit()
    else:
        speak("Sorry, I don't recognize that command. Say 'list commands' to see available options.")

def main():
    """Main function to run the voice assistant."""
    speak("Hello! I am your personal voice assistant. Say 'list commands' to see what I can do.")
    while True:
        command = listen()
        process_command(command)

if __name__ == "__main__":
    main()