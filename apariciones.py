
import random

from rich.console import Console
from rich.panel import Panel

from arte import (
    ANNIE_INMOVIL,
    ANNIE_DEFORMADA,
    ANNIE_FRAGMENTADA
)

console = Console()


def elegir_manifestacion(historial, capitulo):
    """Elige una manifestacion segun la historia."""

    # Durante la ausencia, Annie no debe aparecer.
    if capitulo == "ausencia":
        return None

    manifestaciones = [
        (ANNIE_INMOVIL, "ALGUIEN TE OBSERVA", 5),
        (ANNIE_DEFORMADA, "ALGO ESTA MAL", 2),
        (ANNIE_FRAGMENTADA, "UN RECUERDO INCOMPLETO", 3)
    ]

    # Las decisiones anteriores alteran las probabilidades.
    if "DESTRUYO_CARTA_PROPIA" in historial:
        manifestaciones[1] = (
            ANNIE_DEFORMADA,
            "ALGO ESTA MAL",
            5
        )

    elif "CONSERVO_CARTA_PROPIA" in historial:
        manifestaciones[2] = (
            ANNIE_FRAGMENTADA,
            "UN RECUERDO INCOMPLETO",
            5
        )

    pesos = [elemento[2] for elemento in manifestaciones]

    manifestacion = random.choices(
        manifestaciones,
        weights=pesos,
        k=1
    )[0]

    return manifestacion[:2]


def mostrar_aparicion(historial, capitulo, probabilidad=0.25):
    """Muestra una aparicion ocasional de Annie."""

    if capitulo == "ausencia":
        return False

    if random.random() >= probabilidad:
        return False

    resultado = elegir_manifestacion(historial, capitulo)

    if resultado is None:
        return False

    dibujo, titulo = resultado

    console.print(
        Panel(
            dibujo,
            title=titulo,
            border_style="red"
        )
    )

    console.print(
        "\n[dim]Intentas distinguir su rostro.[/dim]"
    )

    console.print(
        "[red]Pero no puedes recordar como era.[/red]"
    )

    input("\nPresiona ENTER para continuar...")
    return True
