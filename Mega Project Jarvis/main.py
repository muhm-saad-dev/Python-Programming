import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLibrary

recognizer = sr.Recognizer()

def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

def processCommand(c):
    if ("open google" in c.lower()):
        webbrowser.open("https://google.com")
    elif ("open youtube" in c.lower()):
        webbrowser.open("https://youtube.com")
    elif ("open facebook" in c.lower()):
        webbrowser.open("https://facebook.com")
    elif ("open instagram" in c.lower()):
        webbrowser.open("https://instagram.com")
    elif ("open linkedin" in c.lower()):
        webbrowser.open("https://linkedin.com")
    elif (c.lower().startswith("play")):
        song = c.lower().split(" ")[1]
        link = musicLibrary.music[song]
        webbrowser.open(link)


if __name__ == "__main__":
    speak("Initializing Jarvis...")
    while True:
        #Listning for wake word "Jarvis"
        # obtain audio from the microphone
        r = sr.Recognizer()
        try:
            with sr.Microphone() as source:
                print("Listening...")
                audio = r.listen(source)

            print("Recognizing...")
        # recognize speech using Google audio
            word = r.recognize_google(audio)
            if (word.lower() == "jarvis"):
                speak("active yeah")
                #Listen For command
                with sr.Microphone() as source:
                    print("Jarvis Active...")
                    audio = r.listen(source)
                    command = r.recognize_google(audio)

                    processCommand(command)
        except Exception as e:
            print("Error; {0}".format(e))
            
    
