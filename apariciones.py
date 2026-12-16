
import random

from rich.console import Console
from rich.panel import Panel
from arte_visual import mostrar_imagen
from arte import (
    ANNIE_INMOVIL,
    ANNIE_DEFORMADA,
    ANNIE_FRAGMENTADA,
    ANNIE_CERCA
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

    # Aparicion especial: poco frecuente.
    if random.random() < 0.10:
        return aparicion_cercana()

    resultado = elegir_manifestacion(historial, capitulo)


    if resultado is None:
        return False

    dibujo, titulo = resultado
    
    
    mensajes = {
        "ALGUIEN TE OBSERVA": (
            "La figura permanece inmovil.\n\n"
            "Das un paso hacia ella.\n"
            "La distancia no disminuye.\n\n"
            "[red]Pero ahora esta detras de ti.[/red]"
        ),

        "ALGO ESTA MAL": (
            "Su cabeza se inclina lentamente.\n\n"
            "Sus brazos parecen demasiado largos.\n"
            "Su cuerpo se mueve sin producir sonido.\n\n"
            "[red]No recuerdas que Annie se moviera asi.[/red]"
        ),

        "UN RECUERDO INCOMPLETO": (
            "La figura comienza a desaparecer.\n\n"
            "Primero sus manos.\n"
            "Despues sus piernas.\n\n"
            "Intentas recordar su rostro.\n\n"
            "[red]No hay nada que recordar.[/red]"
        )
    }




    imagenes_annie = {
        "ALGUIEN TE OBSERVA": "annie_inmovil",
        "ALGO ESTA MAL": "annie_deformada",
        "UN RECUERDO INCOMPLETO": "annie_fragmentada"
    }

    console.print(f"\n[bold red]{titulo}[/bold red]\n")

    mostrar_imagen(
        imagenes_annie[titulo],
        ancho=70,
        alto=35
    )


    console.print(
        Panel(
            mensajes.get(titulo, "La figura permanece en silencio."),
            border_style="bright_black"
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


def aparicion_cercana():
    """Muestra una aparicion especial de Annie."""

    console.clear()

    console.print(
        Panel(
            "Escuchas algo detras de ti.\n\n"
            "Te das la vuelta.\n\n"
            "[red]No hay nadie.[/red]",
            title="03:04",
            border_style="bright_black"
        )
    )

    input("\nPresiona ENTER para continuar...")

    console.clear()

    console.print("\n[bold red]NO ESTABAS SOLO[/bold red]\n")
    mostrar_imagen("annie_cerca", ancho=70, alto=35)

    console.print(
        Panel(
            "Esta demasiado cerca.\n\n"
            "No recuerdas haberla visto acercarse.\n\n"
            "Su cabello cubre completamente "
            "lo que deberia ser su rostro.\n\n"
            "[bold red]Entonces comprendes que "
            "no esta mirandote a los ojos.[/bold red]\n\n"
            "Esta mirando algo detras de ti.",
            border_style="red"
        )
    )

    input("\nPresiona ENTER para continuar...")
    return True
