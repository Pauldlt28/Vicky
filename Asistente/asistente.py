import sounddevice as sd
import numpy as np
import whisper
import pyttsx3
import requests
import time
import scipy.io.wavfile as wav
import os

# ---------------------------
# CONFIG: MODELO Y OLLAMA
# ---------------------------
OLLAMA_URL = "http://localhost:11434/api/generate"
MODELO = "gpt-oss20b"

print("Cargando Whisper...")
whisper_model = whisper.load_model("base")

print("Inicializando motor de voz...")
engine = pyttsx3.init()
engine.setProperty("rate", 175)

# ---------------------------
# HABLAR
# ---------------------------
def hablar(texto):
    print("Jarvis:", texto)
    engine.say(texto)
    engine.runAndWait()

# ---------------------------
# ESCUCHAR AUDIO
# ---------------------------
def escuchar_audio(segundos=4):
    fs = 44100
    print("Grabando...")
    audio = sd.rec(int(segundos * fs), samplerate=fs, channels=1, dtype='float32')
    sd.wait()

    filename = "entrada.wav"
    audio_int16 = np.int16(audio * 32767)
    wav.write(filename, fs, audio_int16)

    return filename

# ---------------------------
# TRANSCRIBIR VOZ → TEXTO
# ---------------------------
def transcribir():
    archivo = escuchar_audio()
    print("Transcribiendo...")
    print("Ruta del archivo:", archivo)
    print("Existe:", os.path.exists(archivo))
    frase = transcribir().lower()
    print("Transcribí:", frase)
    result = whisper_model.transcribe(archivo, language="es")
    texto = result["text"].strip()
    print("Tú dijiste:", texto)
    return texto

# ---------------------------
# ENVIAR TEXTO A OLLAMA
# ---------------------------
def consultar_ollama(prompt):
    payload = {
        "model": MODELO,
        "prompt": prompt,
        "stream": False
    }
    try:
        response = requests.post(OLLAMA_URL, json=payload).json()
        return response.get("response", "")
    except Exception as e:
        return f"Hubo un error al conectar con Ollama: {e}"

# ---------------------------
# PROCESO PRINCIPAL
# ---------------------------
def main():
    hablar("Jarvis iniciado. Di mi nombre cuando quieras activarme.")

    while True:
        print("\nEsperando palabra clave...")
        frase = transcribir().lower()

        if "jarvis" in frase:
            hablar("Te escucho.")
            comando = transcribir()

            if comando.strip() == "":
                hablar("No entendí, intenta otra vez.")
                continue

            respuesta = consultar_ollama(comando)
            hablar(respuesta)

        time.sleep(0.5)

# ---------------------------
# INICIAR
# ---------------------------
if __name__ == "__main__":
    main()
