
from capitulos import obtener_capitulo, guardar_capitulo

datos = {
    "nota_leida": True,
    "llave_recogida": True,
    "historial": ["LEYO_NOTA", "RECOGIO_LLAVE"]
}

print("Capitulo inicial:", obtener_capitulo(datos))

guardar_capitulo(datos, "incendio")

print("Capitulo actualizado:", obtener_capitulo(datos))

print("Datos completos:", datos)
