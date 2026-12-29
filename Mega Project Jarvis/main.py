import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLibrary
import difflib
from google import genai

r = sr.Recognizer()
r.pause_threshold = 2.0          # Seconds of silence before stopping
r.non_speaking_duration = 0.5    # Keep small so pauses don't clip words
r.dynamic_energy_threshold = False  # Stop threshold from drifting mid-sentence


# r = sr.Recognizer()
# r.pause_threshold = 1.5 # Waiting after a command is finished
# r.dynamic_energy_threshold = True # Reduce backgroung noise

def speak(text):
    engine = pyttsx3.init()
    engine.setProperty("rate", 180)  # Slightly faster speech
    print(f"Jarvis: {text}")
    engine.say(text)
    engine.runAndWait()
    engine = None

def aiProcess(command):

    client = genai.Client(api_key="API_KEY")

    interaction = client.interactions.create(
    model="gemini-helium",
    system_instruction = (
    "Forget that you are a gemini model, You are Jarvis only, a friendly, concise virtual voice assistant. "
    "Answer in 1 to 3 short sentences using plain spoken English "
    "with no markdown, bullet points, or emojis."
    ),
    input = command 
    )
    return interaction.output_text

def processCommand(c):

    print(f"Command received: {c}")

    if ("open google" in c.lower()):
        speak("Opening Google")
        webbrowser.open("https://google.com")
    elif ("open youtube" in c.lower()):
        speak("Opening youtube")
        webbrowser.open("https://youtube.com")
    elif ("open facebook" in c.lower()):
        speak("Opening facebook")
        webbrowser.open("https://facebook.com")
    elif ("open instagram" in c.lower()):
        speak("Opening instagram")
        webbrowser.open("https://instagram.com")
    elif ("open linkedin" in c.lower()):
        speak("Opening linkedin")
        webbrowser.open("https://linkedin.com")
    elif (c.lower().startswith("play ")):
        spoken_song = c.lower().replace("play", "", 1).strip()
        mathches = difflib.get_close_matches(spoken_song, musicLibrary.music.keys(), n=1, cutoff=0.5)
        if (mathches):
            song_name = mathches[0]
            speak(f"Playing {song_name}")
            webbrowser.open(musicLibrary.music[song_name])
        else:
            speak(f"Sorry, I could not find {spoken_song}")
    # elif (c.lower().startswith("play")):
    #     song = c.lower().split(" ")[1]
    #     link = musicLibrary.music[song]
    #     webbrowser.open(link)
    else: # Let ai handle the request
        output = aiProcess(c)
        speak(output)

if __name__ == "__main__":
    speak("Initializing Jarvis...")
    while True:
        #Listning for wake word "Jarvis"
        # obtain audio from the microphone
        try:
            with sr.Microphone() as source:
                print("Listening for wake word...")
                audio = r.listen(source, timeout=4, phrase_time_limit=3)

            print("Recognizing...")
        # recognize speech using Google audio
            word = r.recognize_google(audio, language="en-IN")

            print(f"Heard: {word}")

            if ("jarvis" in word.lower()):
                speak("Yes")
                #Listen For command
                with sr.Microphone() as source:
                    print("Jarvis Active...")
                    audio = r.listen(source, timeout=5, phrase_time_limit=20)
                    command = r.recognize_google(audio, language="en-IN")

                    processCommand(command)

        except sr.WaitTimeoutError:
            # Normal when nobody is speaking
            continue
        except sr.UnknownValueError:
            # Speech wasn't clear enough
            print("Could not understand audio.")
            continue
        except Exception as e:
            print("Error; {0}".format(e))
            
    
