import pyttsx3

engine = pyttsx3.init()

def hablar(texto):
    engine.say(texto)
    engine.runAndWait()
