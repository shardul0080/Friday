import speech_recognition as sr 
import webbrowser
import pyttsx3
import musicLibrary
recognizer = sr.Recognizer()
engine = pyttsx3.init()
def speak(text):
   engine.runAndWait()
   engine.say(text)

def processCommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open youtube"in c.lower():
        webbrowser.open("https://youtube.com")
    elif "open facebook"in c.lower(): 
        webbrowser.open("https://facebook.com") 
    elif "open whatsapp"in c.lower(): 
        webbrowser.open("https://whatsapp.com") 
    elif "open instagram"in c.lower(): 
        webbrowser.open("https://instagram.com")    
    elif  c.lower().startswith("play"): 
        song = c.lower().split(" ")[1]
        musicLibrary.music[song]
        link=musicLibrary.music[song]
        webbrowser.open(link)
    elif "show news"in c.lower(): 
        webbrowser.open("https://www.ndtv.com/india-news/centre-withdraws-income-tax-bill-2025-that-was-introduced-in-lok-sabha-in-february-9045972")    
    elif "exit" in c.lower() or "quit" in c.lower():
        speak("Goodbye, boss.")
        return False
    else:
        speak(c)
    return True



if __name__=="__main__":
    speak("hello..boss")
    while True:
        r= sr.Recognizer()
        print("recognising...")
        try:
             with sr.Microphone() as source:
                  print("listining...")
                  audio = r.listen(source,timeout=4,phrase_time_limit=2)
             word = r.recognize_google(audio)
             if(word.lower()== "friday"):
                speak("yesboss..")
                with sr.Microphone() as source:
                    print("friday activated...")
                    audio = r.listen(source,timeout=4,phrase_time_limit=2)
                    command = r.recognize_google(audio)
                    processCommand(command)
                    if not processCommand(command):
                        break  # Exit loop if "exit"

        except Exception as e:
            print("error; {0}".format(e)) 


             


