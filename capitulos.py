
CAPITULOS = [
    "habitacion_304",
    "pasillo",
    "laberinto",
    "recuerdo",
    "incendio",
    "ausencia",
    "palabras",
    "archivo_annie",
    "conversacion",
    "finales"
]


def obtener_capitulo(datos):
    """Devuelve el capitulo guardado o el inicial."""

    if not isinstance(datos, dict):
        return CAPITULOS[0]

    capitulo = datos.get("capitulo", CAPITULOS[0])

    if capitulo not in CAPITULOS:
        return CAPITULOS[0]

    return capitulo


def guardar_capitulo(datos, capitulo):
    """Actualiza el capitulo dentro de los datos."""

    if capitulo not in CAPITULOS:
        raise ValueError("Capitulo desconocido")

    datos["capitulo"] = capitulo

    return datos

def registrar_capitulo_actual(capitulo, historial):
    """Guarda la ubicacion sin perder el progreso."""

    from guardado import cargar_partida, guardar_partida

    datos = cargar_partida()

    if datos is None:
        datos = {
            "nota_leida": False,
            "llave_recogida": False,
            "historial": []
        }

    guardar_capitulo(datos, capitulo)

    datos["historial"] = historial.copy()

    guardar_partida(datos)
