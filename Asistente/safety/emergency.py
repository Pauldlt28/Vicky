# safety/emergency.py

import unicodedata

from alerts.whatsapp_alert import notificar_emergencia_async

PALABRAS = [
    "ayuda",
    "me caí",
    "me duele",
    "emergencia",
    "no puedo moverme",
]


def _sin_tildes(s: str) -> str:
    """Vosk suele devolver texto sin acentos; normalizamos para poder coincidir."""
    return "".join(
        c
        for c in unicodedata.normalize("NFD", s)
        if unicodedata.category(c) != "Mn"
    )


def detectar_emergencia(frase):
    """
    Devuelve True si la frase contiene alguna señal de emergencia configurada.
    """
    frase_norm = _sin_tildes(frase.lower())
    return any(_sin_tildes(p.lower()) in frase_norm for p in PALABRAS)


def disparar_alertas_emergencia(frase_original: str) -> None:
    """
    Notifica por WhatsApp según .env: WHATSAPP_CONTACTS_JSON o WHATSAPP_PHONE + WHATSAPP_API_KEY.
    La llamada retorna de inmediato; el envío ocurre en segundo plano.
    """
    if not frase_original or not frase_original.strip():
        return
    notificar_emergencia_async(frase_original.strip())
