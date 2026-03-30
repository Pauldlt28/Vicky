# safety/silence_monitor.py

import time

ULTIMA_INTERACCION = time.time()

def actualizar_interaccion():
    global ULTIMA_INTERACCION
    ULTIMA_INTERACCION = time.time()