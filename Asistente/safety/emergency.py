# safety/emergency.py

PALABRAS = [
    "ayuda",
    "me caí",
    "me duele",
    "emergencia",
    "no puedo moverme"
]

def detectar_emergencia(frase):
    frase = frase.lower()
    return any(p in frase for p in PALABRAS)