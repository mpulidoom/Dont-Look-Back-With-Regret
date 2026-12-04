
import json
from pathlib import Path

# El archivo se guarda en la carpeta del juego.
RUTA_GUARDADO = Path(__file__).resolve().parent / "partida.json"


def guardar_partida(datos):
    """Guarda el estado del juego en formato JSON."""

    with open(RUTA_GUARDADO, "w", encoding="utf-8") as archivo:
        json.dump(
            datos,
            archivo,
            indent=4,
            ensure_ascii=False
        )


def cargar_partida():
    """Recupera los datos guardados anteriormente."""

    if not RUTA_GUARDADO.exists():
        return None

    try:
        with open(RUTA_GUARDADO, "r", encoding="utf-8") as archivo:
            datos = json.load(archivo)

        if not isinstance(datos, dict):
            return None

        return datos

    except (OSError, json.JSONDecodeError):
        return None
