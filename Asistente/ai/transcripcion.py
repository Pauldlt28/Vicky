# ai/transcripcion.py

import sounddevice as sd
import numpy as np
from vosk import Model, KaldiRecognizer
import json
import time
import queue

print("Cargando modelo Vosk offline...")
model = Model("modelos/vosk-model-small-es-0.42")
recognizer = KaldiRecognizer(model, 16000)

audio_queue = queue.Queue()


def callback(indata, frames, t, status):
    audio_queue.put(bytes(indata))


def transcribir_audio(duracion=3):
    print("Escuchando...")

    audio_queue.queue.clear()
    inicio = time.time()

    with sd.RawInputStream(
        samplerate=16000,
        blocksize=4000,
        dtype="int16",
        channels=1,
        callback=callback
    ):

        while time.time() - inicio < duracion:
            sd.sleep(50)  # micro-pausa sin bloquear

    texto_final = ""
    while not audio_queue.empty():
        data = audio_queue.get()
        if recognizer.AcceptWaveform(data):
            result = json.loads(recognizer.Result())
            texto_final += " " + result.get("text", "")

    texto_final = texto_final.strip()

    if texto_final == "":
        return ""

    print(f"Reconocido: {texto_final}")
    return texto_final