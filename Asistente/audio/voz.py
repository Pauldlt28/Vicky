# audio/voz.py

import pyttsx3

engine = pyttsx3.init()
engine.setProperty("rate", 175)

def hablar(texto):
    engine.say(texto)
    engine.runAndWait()