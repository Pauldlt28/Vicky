import json
import logging
import os
import threading
from pathlib import Path
from typing import Any, Dict, List

import requests
#importamos dotenv para cargar las variables
from dotenv import load_dotenv

# Carga .env desde el directorio del proyecto Asistente (junto a main.py)
_ASISTENTE_ROOT = Path(__file__).resolve().parent.parent
load_dotenv(_ASISTENTE_ROOT / ".env")
#logger para el registro de errores
logger = logging.getLogger(__name__)

def _contactos_desde_env() -> List[Dict[str, Any]]:
    """
    Contactos desde WHATSAPP_CONTACTS_JSON (lista JSON en una línea en .env), o bien
    un único destino con WHATSAPP_PHONE + WHATSAPP_API_KEY si el JSON no está definido.

    Por elemento en JSON:
      {"nombre": "Hijo", "phone": "521XXXXXXXXXX", "api_key": "clave_callmebot"}

    CallMeBot suele usar un api_key por número registrado.
    """
    raw = os.getenv("WHATSAPP_CONTACTS_JSON", "").strip()
    if raw:
        try:
            data = json.loads(raw)
        except json.JSONDecodeError as e:
            logger.error("WHATSAPP_CONTACTS_JSON no es JSON válido: %s", e)
            return []
        if not isinstance(data, list):
            logger.error("WHATSAPP_CONTACTS_JSON debe ser una lista de objetos.")
            return []
        if data:
            return data

    phone = (
        os.getenv("WHATSAPP_PHONE", "").strip()
        or os.getenv("CALLMEBOT_PHONE", "").strip()
    )
    api_key = (
        os.getenv("WHATSAPP_API_KEY", "").strip()
        or os.getenv("CALLMEBOT_API_KEY", "").strip()
    )
    nombre = (
        os.getenv("WHATSAPP_CONTACTO_NOMBRE", "").strip() or "Emergencia"
    )
    if phone and api_key:
        logger.info(
            "Usando WHATSAPP_PHONE + WHATSAPP_API_KEY (WHATSAPP_CONTACTS_JSON vacío o ausente)."
        )
        return [{"nombre": nombre, "phone": phone, "api_key": api_key}]

    logger.warning(
        "Sin destinos WhatsApp: define WHATSAPP_CONTACTS_JSON o WHATSAPP_PHONE y WHATSAPP_API_KEY en .env."
    )
    return []


def enviar_whatsapp(mensaje: str, phone: str, api_key: str, nombre_contacto: str = "") -> bool:
    """
    Envía un mensaje vía CallMeBot a un número concreto.
    Retorna True si la petición HTTP terminó sin excepción (no valida el cuerpo de la API).
    """
    mensaje_seguro = requests.utils.quote(mensaje)
    url = (
        f"https://api.callmebot.com/whatsapp.php?"
        f"phone={phone}&text={mensaje_seguro}&apikey={api_key}"
    )
    etiqueta = nombre_contacto or phone
    try:
        resp = requests.get(url, timeout=10)
        body = (resp.text or "").strip()
        if resp.status_code != 200:
            logger.warning(
                "WhatsApp a %s: HTTP %s — %s",
                etiqueta,
                resp.status_code,
                body[:500],
            )
            return False
        if "ERROR" in body.upper():
            logger.warning("CallMeBot rechazó el envío a %s: %s", etiqueta, body[:500])
            return False
        logger.info("WhatsApp encolado correctamente a %s. Respuesta: %s", etiqueta, body[:200])
        return True
    except requests.RequestException as e:
        logger.warning("Error de red enviando WhatsApp a %s: %s", etiqueta, e)
        return False


def _enviar_alerta_todos_contactos(mensaje: str) -> None:
    for contacto in _contactos_desde_env():
        nombre = str(contacto.get("nombre", contacto.get("label", "")))
        phone = str(contacto.get("phone", "")).strip()
        api_key = str(contacto.get("api_key", "")).strip()
        if not phone or not api_key:
            logger.warning("Contacto omitido (falta phone o api_key): %s", nombre or contacto)
            continue
        try:
            enviar_whatsapp(mensaje, phone=phone, api_key=api_key, nombre_contacto=nombre)
        except Exception as e:
            logger.exception("Error inesperado enviando a %s: %s", nombre or phone, e)


def notificar_emergencia_async(frase_detectada: str) -> None:
    """
    Encola el envío en un hilo demonio: fallos de red o de la API no bloquean
    ni detienen el hilo principal del asistente.
    """

    def _worker() -> None:
        try:
            texto = (
                f"🚨 Vicky — posible emergencia.\n"
                f"Transcripción reciente: {frase_detectada.strip()}"
            )
            _enviar_alerta_todos_contactos(texto)
        except Exception as e:
            logger.exception("Fallo en worker de alertas WhatsApp: %s", e)

    threading.Thread(target=_worker, name="whatsapp-emergencia", daemon=True).start()

#--------------------------------------------------------------------
#prueba manual para enviar una alerta de emergencia

if __name__ == "__main__":
    import logging
    import time

    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s: %(message)s")
    print("Iniciando prueba manual (usa la misma config de .env que el asistente)...")
    notificar_emergencia_async("Me caí en la cocina y no puedo levantarme.")
    time.sleep(3)
    print("Prueba finalizada.")
