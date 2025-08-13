import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import os

# Initialize the recognizer and text-to-speech engine
recognizer = sr.Recognizer()
talker = pyttsx3.init()

# Set your name here
user_name = "Duaa"

# Function to speak text
def speak(text):
    print("Assistant:", text)
    talker.say(text)
    talker.runAndWait()

# Main loop
with sr.Microphone() as source:
    speak("How can I help you?")
    print("Listening...")

    try:
        audio = recognizer.listen(source)
        command = recognizer.recognize_google(audio)
        command = command.lower()
        print("You said:", command)

        # Respond with your name
        if "what is my name" in command or "tell me my name" in command:
            speak(f"Your name is {user_name}.")

        elif "time" in command:
            current_time = datetime.datetime.now().strftime("%I:%M %p")
            speak(f"The current time is {current_time}.")

        elif "date" in command or "what is today" in command:
            today = datetime.datetime.now().strftime("%A, %B %d, %Y")
            speak(f"Today is {today}.")

        elif "open google" in command:
            webbrowser.open("https://www.google.com")
            speak("Opening Google")

        elif "open youtube" in command:
            webbrowser.open("https://www.youtube.com")
            speak("Opening YouTube")

        elif "search for" in command:
            query = command.replace("search for", "").strip()
            url = f"https://www.google.com/search?q={query}"
            webbrowser.open(url)
            speak(f"Searching for {query} on Google")

        elif "open notepad" in command:
            os.system("notepad.exe")
            speak("Opening Notepad")

        elif "exit" in command or "stop" in command:
            speak("Goodbye!")
            exit()

        else:
            speak("Sorry, I didn't understand that.")

    except sr.UnknownValueError:
        speak("Sorry, I couldn't understand what you said.")
    except sr.RequestError:
        speak("Could not connect to the speech recognition service.")
#  so so so i can only perform following comands said han ....
# "What is my name"	Says your name ("Duaa")
# "What is the time"	Gives current time
# "What is today’s date"	Tells today's full date
# "Open Google" / "Open YouTube"	Opens website
# "Search for Python programming"	Searches Google
# "Open Notepad"	Launches Notepad app
# "Stop" or "Exit"	Closes the program
