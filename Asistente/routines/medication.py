# routines/medication.py

from datetime import datetime

MEDICAMENTOS = [
    {"nombre": "Aspirina", "hora": "09:00"},
    {"nombre": "Presión", "hora": "21:00"},
]

def verificar_medicamentos():
    ahora = datetime.now().strftime("%H:%M")

    for med in MEDICAMENTOS:
        if ahora == med["hora"]:
            return f"Es hora de tomar {med['nombre']}"

    return None