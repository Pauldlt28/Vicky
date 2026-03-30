import subprocess

def ollama_query(prompt):
    try:
        process = subprocess.run(
            ["ollama", "run", "llama3:instruct"],
            input=prompt.encode("utf-8"),
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )
        return process.stdout.decode("utf-8").strip()
    except Exception as e:
        return f"Error con la IA local: {str(e)}"


def analizar(frase):
    frase = frase.lower()

    # Respuestas rápidas (sin IA)
    respuestas_rapidas = {
        "hola": "Hola, ¿cómo se siente hoy?",
        "como estas": "Estoy aquí para ayudarle en lo que necesite.",
        "gracias": "Con gusto, para eso estoy.",
        "que hora es": None,
        "que dia es": None
    }

    for clave, respuesta in respuestas_rapidas.items():
        if clave in frase:
            if respuesta:
                return respuesta

            if clave == "que hora es":
                import datetime
                hora = datetime.datetime.now().strftime("%I:%M %p")
                return f"Son las {hora}"

            if clave == "que dia es":
                import datetime
                fecha = datetime.datetime.now().strftime("%A %d de %B del %Y")
                return f"Hoy es {fecha}"

    # Si no coincide con respuestas rápidas → usar Llama 3
    prompt = f"""
Eres un asistente amable que cuida de un adulto mayor.

Usuario: "{frase}"

Responde con calma y en frases cortas.
"""

    respuesta_ia = ollama_query(prompt)

    if not respuesta_ia:
        return "No pude entender eso. ¿Puede repetirlo?"

    return respuesta_ia
