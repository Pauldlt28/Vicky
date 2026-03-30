import requests

def enviar_whatsapp(mensaje: str):
    """
    Envia un mensaje de WhatsApp mediante CallMeBot
    Requiere:
      - phone: numero con el codigo de pais 52
      - api_key: proporcionada por CallMeBot
    """
    phone = "521XXXXXXXXXX"         # <-- Reemplaza con el número del tutor
    api_key = "TU_API_KEY_AQUI"     # <-- Reemplaza tu API KEY
    mensaje = requests.utils.quote(mensaje)

    url = f"https://api.callmebot.com/whatsapp.php?phone={phone}&text={mensaje}&apikey={api_key}"

    try:
        requests.get(url, timeout=10)
        print("Mensaje de WhatsApp enviado correctamente.")
    except Exception as e:
        print("Error enviando WhatsApp:", e)