import sounddevice as sd
from scipy.io.wavfile import write

DURACION = 5         # segundos
FRECUENCIA = 44100   # calidad buena
ARCHIVO = "audio.wav"

def grabar_audio():
    print("Grabando audio...")
    grabacion = sd.rec(int(DURACION * FRECUENCIA), samplerate=FRECUENCIA, channels=1)
    sd.wait()
    write(ARCHIVO, FRECUENCIA, grabacion)
    print("Audio guardado:", ARCHIVO)