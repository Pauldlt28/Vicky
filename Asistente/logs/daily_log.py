from datetime import datetime

def registrar(evento):
    fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("asistente.log", "a", encoding="utf-8") as f:
        f.write(f"{fecha} | {evento}\n")
