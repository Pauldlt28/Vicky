# main.py

import logging
import time

logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s: %(message)s")

from ai.transcripcion import transcribir_audio
from ai.razonamiento import pensar
from audio.voz import hablar
from safety.emergency import detectar_emergencia, manejar_posible_emergencia
from safety.silence_monitor import actualizar_interaccion
from routines.medication import verificar_medicamentos

HOTWORD = ["hey vicky", "ey vicky", "hey bicky", "ey biki", "hey wiki", "ey viki", "ey becky", "hey beki","jae wiki", "vicky", "biki", "viki"]

def contiene_hotword(texto):
    texto = texto.lower()
    return any(hw in texto for hw in HOTWORD)


print("\nAsistente pasivo esperando 'Hey Vicky'.")
print("Presiona CTRL + C para salir.\n")

while True:
    texto = transcribir_audio()   # <<< YA NO USA ARCHIVOS
    actualizar_interaccion()

    if texto.strip() == "":
        continue

    # Detectar medicamentos
    recordatorio = verificar_medicamentos()
    if recordatorio:
        hablar(recordatorio)

    # Detectar emergencias
    if detectar_emergencia(texto):
        manejar_posible_emergencia(texto)
        continue

    # Hotword detectada
    if contiene_hotword(texto):
        hablar("Hola, ¿en qué puedo ayudarte?")

        # --- MODO ASISTENTE ---
        while True:
            print("Escuchando frase en modo asistente...")
            frase = transcribir_audio()  # <<< DIRECTO DESDE MICROFONO
            actualizar_interaccion()
            print(f"Frase reconocida: '{frase}'")

            if frase.strip() == "":
                print("Frase vacía, continuando...")
                continue
            if detectar_emergencia(frase):
                manejar_posible_emergencia(frase)
                continue

            if "gracias" in frase.lower() or "eso es todo" in frase.lower():
                hablar("De acuerdo, estaré atenta por si me necesitas.")
                break

            # Procesar solicitud
            print("Procesando solicitud con IA...")
            respuesta = pensar(frase)
            print(f"Respuesta generada: '{respuesta}'")
            hablar(respuesta)
            """
            frase = transcribir_audio()  # <<< DIRECTO DESDE MICROFONO
            actualizar_interaccion()

            if frase.strip() == "":
                continue

            if detectar_emergencia(frase):
                hablar(
                    "Parece que necesita ayuda. ¿Quiere que avise a su contacto de emergencia?"
                )
                disparar_alertas_emergencia(frase)
                continue

            if "gracias" in frase.lower() or "eso es todo" in frase.lower():
                hablar("De acuerdo, estaré atenta por si me necesitas.")
                break

            # Procesar solicitud
            respuesta = pensar(frase)
            hablar(respuesta)
            """
