from guardado import cargar_partida, guardar_partida
# SISTEMA DE MEMORIA
# DON'T LOOK BACK WITH REGRET



def registrar_evento(historial, evento):
    """Registra un recuerdo y lo guarda en el archivo."""

    if evento not in historial:
        historial.append(evento)

    datos = cargar_partida()

    if datos is None:
        datos = {
            "nota_leida": False,
            "llave_recogida": False,
            "historial": []
        }

    datos["historial"] = historial.copy()

    guardar_partida(datos)




def crear_registro(historial):
    """Compara lo ocurrido con la version del edificio."""

    if "LEYO_CARTA_303" in historial:
        realidad = (
            "Encontraste una carta sin terminar "
            "sobre la cama de la habitacion 303."
        )

        edificio = (
            "La habitacion 303 lleva diecisiete "
            "anos desocupada. No existe registro "
            "de ninguna carta."
        )

    elif "MIRO_ESPEJO_303" in historial:
        realidad = (
            "Viste una figura femenina reflejada "
            "en el espejo de la habitacion 303."
        )

        edificio = (
            "El espejo de la habitacion 303 "
            "fue retirado hace varios anos."
        )

    elif "ABRIO_ARMARIO_303" in historial:
        realidad = (
            "Encontraste dos abrigos dentro "
            "del armario de la habitacion 303."
        )

        edificio = (
            "El armario fue encontrado vacio."
        )

    elif "LEYO_NOTA" in historial:
        realidad = (
            "Encontraste y leiste la nota "
            "de advertencia de la habitacion 304."
        )

        edificio = (
            "No se encontro ninguna nota "
            "en la habitacion 304."
        )

    elif "RECOGIO_LLAVE" in historial:
        realidad = "Encontraste una llave oxidada."

        edificio = (
            "No se encontraron objetos "
            "en la habitacion."
        )

    else:
        realidad = "No hay recuerdos suficientes."
        edificio = "No se detectaron acontecimientos."

    return realidad, edificio
