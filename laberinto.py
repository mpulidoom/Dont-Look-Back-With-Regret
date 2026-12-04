
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt

from memoria import registrar_evento
from capitulos import registrar_capitulo_actual
console = Console()

RECUERDOS = [
    "Habia alguien esperando una respuesta.",
    "Recuerdas una conversacion que terminaste demasiado pronto.",
    "Alguien intento acercarse. Tu retrocediste.",
    "Hay una puerta al final. Esta vez no desaparece."
]


def recorrer_laberinto(historial, nivel=0):
    """
    Funcion recursiva: permite avanzar por niveles
    y regresar usando las llamadas anteriores.

    Devuelve True si el jugador llega al final.
    """

    console.clear()

    console.print(
        Panel(
            f"PROFUNDIDAD: {nivel}\n\n"
            f"{RECUERDOS[nivel]}",
            title="LABERINTO DE RECUERDOS",
            border_style="red"
        )
    )

    if nivel == 3:
        console.print(
            "\n[red]Una puerta aparece frente a ti.[/red]"
        )
        console.print("[1] Abrir la puerta")
        console.print("[2] Retroceder")

        opcion = Prompt.ask(
            "\nQue deseas hacer?",
            choices=["1", "2"]
        )

        if opcion == "1":
            registrar_evento(
                historial, "SUPERO_LABERINTO"
            )

            console.print(
                Panel(
                    "La puerta se abre.\n\n"
                    "Detras no hay otra habitacion.\n\n"
                    "Solo una fotografia rota.\n\n"
                    "[red]Reconoces tu propia silueta, "
                    "pero no recuerdas quien "
                    "estaba a tu lado.[/red]",
                    title="EL ULTIMO RECUERDO",
                    border_style="red"
                )
            )

            input("\nPresiona ENTER para continuar...")
            return True

        return False

    console.print("\n[1] Avanzar por el pasillo")
    console.print("[2] Retroceder")

    opcion = Prompt.ask(
        "\nQue deseas hacer?",
        choices=["1", "2"]
    )

    if opcion == "1":

        llego_al_final = recorrer_laberinto(
            historial, nivel + 1
        )

        if llego_al_final:
            return True


        return recorrer_laberinto(historial, nivel)

    return False



def explorar_laberinto(historial):
    """Punto de entrada al laberinto."""

    registrar_evento(
        historial, "ENTRO_LABERINTO"
    )

    registrar_capitulo_actual(
        "laberinto",
        historial
    )


    llego_al_final = recorrer_laberinto(historial)

    if llego_al_final:
        console.print(
            "[green]Has encontrado la salida "
            "del laberinto.[/green]"
        )
    else:
        console.print(
            "[yellow]Abandonas el laberinto.[/yellow]"
        )

    input("\nPresiona ENTER para regresar...")
    return llego_al_final
