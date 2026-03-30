# ai/razonamiento.py

import subprocess

def consultar_ollama(prompt):
    try:
        proceso = subprocess.run(
            ["ollama", "run", "llama3:instruct"],
            input=prompt.encode("utf-8"),
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )

        return proceso.stdout.decode("utf-8").strip()

    except Exception as e:
        return f"Error consultando la IA local: {e}"


def pensar(frase):
    prompt = f"""
Eres un asistente amable y cálido.
Hablas de forma breve, clara y respetuosa.

Usuario dijo: "{frase}"

Responde de forma natural.
"""

    respuesta = consultar_ollama(prompt)

    if not respuesta:
        return "No pude procesar eso, ¿puede repetirlo?"

    return respuesta