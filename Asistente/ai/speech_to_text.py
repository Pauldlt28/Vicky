import whisper
import os

# Cargar modelo ultra rápido para CPU
model = whisper.load_model("tiny")

def transcribir_audio():
    """
    Transcribe el audio de un archivo a texto.
    """

    archivo = "audio.wav"

    if not os.path.exists(archivo):
        print("No existe el archivo de audio:", archivo)
        return ""

    print("Transcribiendo audio...")

    try:
        resultado = model.transcribe(
            archivo,
            language="es",
            fp16=False,
            temperature=0.0,
            no_speech_threshold=0.2,
            condition_on_previous_text=False
        )
        
        #texto = resultado["text"].strip()
        texto = str(resultado.get("text", "")).strip()
        print("Texto detectado:", texto)
        return texto

    except Exception as e:
        print("Error al transcribir:", e)
        return ""