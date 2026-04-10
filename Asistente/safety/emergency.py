# safety/emergency.py

import unicodedata

from alerts.whatsapp_alert import notificar_emergencia_async
from audio.voz import hablar
from ai.transcripcion import transcribir_audio

# Entre 5 y 10 s para confirmación por voz tras una posible emergencia
DURACION_CONFIRMACION_EMERGENCIA = 8

PALABRAS_AFIRMACION = [
    "ok",
    "vale",
    "claro",
    "correcto",
    "dale",
    "envialo",
    "envíalo",
    "mandalo",
    "mándalo",
    "manda",
    "envia",
    "envía",
    "adelante",
    "hazlo",
    "por favor",
    "avisales",
    "avísales",
    "confirmo",
    "si por favor",
]

PALABRAS_NEGACION = [
    "estoy bien",
    "todo bien",
    "todo esta bien",
    "todo está bien",
    "falsa alarma",
    "cancela",
    "cancelar",
    "no envies",
    "no envíes",
    "tranquilo",
    "tranquila",
    "nada",
    "mejor no",
]

MENSAJE_CONFIRMACION_EMERGENCIA = (
    "¿He detectado una posible emergencia, quieres que envíe un mensaje "
    "a tus contactos o todo está bien?"
)

PALABRAS = [
    "ayuda",
    "me cai",
    "me duele",
    "emergencia",
    "no puedo moverme",
    "no puedo levantarme",
    "auxilio", 
    "llama a mi familia",
    "llama a mi doctor",
]


def _sin_tildes(s: str) -> str:
    """Vosk suele devolver texto sin acentos; normalizamos para poder coincidir."""
    return "".join(
        c
        for c in unicodedata.normalize("NFD", s)
        if unicodedata.category(c) != "Mn"
    )


def detectar_emergencia(frase):
    #Devuelve True si la frase contiene alguna señal de emergencia configurada.
    frase_norm = _sin_tildes(frase.lower())
    return any(_sin_tildes(p.lower()) in frase_norm for p in PALABRAS)


def _contiene_alguna(frase_norm: str, palabras: list[str]) -> bool:
    return any(_sin_tildes(p.lower()) in frase_norm for p in palabras)


def _respuesta_es_afirmativa(frase_norm: str) -> bool:
    if not frase_norm:
        return False
    tokens = frase_norm.split()
    if "si" in tokens:
        return True
    if _contiene_alguna(frase_norm, PALABRAS_AFIRMACION):
        return True
    if "envia" in frase_norm or "manda" in frase_norm:
        return True
    return False


def _respuesta_es_negativa(frase_norm: str) -> bool:
    if not frase_norm:
        return False
    tokens = frase_norm.split()
    if "no" in tokens:
        return True
    return _contiene_alguna(frase_norm, PALABRAS_NEGACION)


def manejar_posible_emergencia(frase_original: str) -> None:
    """
    Pregunta por voz, escucha hasta DURACION_CONFIRMACION_EMERGENCIA segundos
    y decide: confirmar envío, cancelar o enviar si hay silencio (por seguridad).
    """
    hablar(MENSAJE_CONFIRMACION_EMERGENCIA)
    respuesta = transcribir_audio(duracion=DURACION_CONFIRMACION_EMERGENCIA)
    resp_norm = _sin_tildes(respuesta.lower().strip()) if respuesta else ""

    if not resp_norm:
        disparar_alertas_emergencia(frase_original)
        return

    if _respuesta_es_negativa(resp_norm):
        hablar("Entendido, me alegra que estés bien")
        return

    if _respuesta_es_afirmativa(resp_norm):
        disparar_alertas_emergencia(frase_original)
        return

    # Respuesta no clara: se prioriza la seguridad y se envía
    disparar_alertas_emergencia(frase_original)


def disparar_alertas_emergencia(frase_original: str) -> None:
    """
    Notifica por WhatsApp según .env: WHATSAPP_CONTACTS_JSON o WHATSAPP_PHONE + WHATSAPP_API_KEY.
    La llamada retorna de inmediato; el envío ocurre en segundo plano.
    """
    if not frase_original or not frase_original.strip():
        return
    notificar_emergencia_async(frase_original.strip())
