RESPUESTAS_POSITIVAS = [
    "si",
    "estoy bien",
    "todo bien",
    "no pasa nada",
    "me encuentro bien"
]

RESPUESTAS_NEGATIVAS = [
    "no",
    "mal",
    "me siento mal",
    "ayuda",
    "me duele"
]

def evaluar_respuesta(frase):
    frase = frase.lower()

    for r in RESPUESTAS_POSITIVAS:
        if r in frase:
            return "OK"

    for r in RESPUESTAS_NEGATIVAS:
        if r in frase:
            return "MAL"

    return "DESCONOCIDO"
