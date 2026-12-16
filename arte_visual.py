import os
import subprocess
from rich.console import Console

console = Console()

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
IMAGES_DIR = os.path.join(BASE_DIR, "imagenes")

IMAGENES = {
    "habitacion_304": "HABITACION_304.png",
    "habitacion_304_v2": "HABITACION_304_V2.png",
    "habitacion_304_v3": "HABITACION_304_V3.png",
    "annie": "ANNIE.png",
    "annie_inmovil": "ANNIE_INMOVIL.png",
    "annie_deformada": "ANNIE_DEFORMADA.png",
    "annie_fragmentada": "ANNIE_FRAGMENTADA.png",
    "annie_cerca": "ANNIE_CERCA.png",
    "habitacion_303": "HABITACION_303.png",
    "recuerdo": "RECUERDO.png",
       "incendio": "INCENDIO.png",
    "ausencia": "AUSENCIA.png",
    "palabras": "PALABRAS.png",
    "archivo_annie": "ARCHIVO_ANNIE.png",
    "pasillo": "PASILLO.png",
    "laberinto": "LABERINTO.png",
}

def mostrar_imagen(clave, ancho=90, alto=35):
    if clave not in IMAGENES:
        console.print(f"[red]No existe la imagen: {clave}[/red]")
        return
    """Muestra una imagen del juego en la terminal utilizando Chafa."""
    ruta = os.path.join(IMAGES_DIR, IMAGENES[clave])

    if not os.path.exists(ruta):
        console.print(f"[red]No se encontro el archivo: {ruta}[/red]")
        return

    try:
        subprocess.run(
            [
                "chafa",
                "--format", "symbols",
                "--colors", "full",
                "--symbols", "block",
                "--size", f"{ancho}x{alto}",
                ruta,
            ],
            check=False
        )
    except FileNotFoundError:
        console.print(
            "[red]Chafa no esta instalado o no se encuentra en el PATH.[/red]"
        )