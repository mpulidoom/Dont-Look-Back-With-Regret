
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


def acertijo_del_silencio(historial):
    """Acertijo sobre el recuerdo que el protagonista evita."""

    console.print(
        Panel(
            "Tres frases aparecen sobre la puerta:\n\n"
            "Ella esperaba que hablaras.\n"
            "Tu sabias lo que sentias.\n"
            "La respuesta nunca llego.\n\n"
            "[red]¿Que ocurrio realmente?[/red]",
            title="LA PUERTA QUE RECUERDA",
            border_style="red"
        )
    )

    console.print("\n[1] Annie nunca quiso escucharme.")
    console.print("[2] Tenia miedo de expresar lo que sentia.")
    console.print("[3] Nunca senti nada por ella.")

    respuesta = Prompt.ask(
        "\nElige tu respuesta",
        choices=["1", "2", "3"]
    )

    if respuesta == "2":
        registrar_evento(
            historial, "RESOLVIO_ACERTIJO_SILENCIO"
        )

        console.print(
            Panel(
                "La cerradura comienza a girar.\n\n"
                "Recuerdas todas las veces que "
                "quisiste decir algo.\n\n"
                "[italic]Y todas las veces "
                "que elegiste callar.[/italic]\n\n"
                "[green]La puerta se abre.[/green]",
                title="UN RECUERDO ACEPTADO",
                border_style="green"
            )
        )

        input("\nPresiona ENTER para continuar...")
        return True

    console.print(
        Panel(
            "La puerta permanece cerrada.\n\n"
            "Al otro lado escuchas tres golpes.\n\n"
            "Una figura aparece detras de ti.\n"
            "Su rostro esta completamente oculto.\n\n"
            "[red]Cuando te das la vuelta, "
            "ya no esta.[/red]",
            title="EL LABERINTO TE RECHAZA",
            border_style="red"
        )
    )

    input("\nPresiona ENTER para intentarlo nuevamente...")
    return False


def acertijo_del_espejo(historial):
    """Acertijo basado en los registros contradictorios."""

    console.print(
        Panel(
            "EXPEDIENTE 303\n\n"
            "[green]TU RECUERDO:[/green]\n"
            "Viste una mujer detras de ti.\n"
            "Al darte la vuelta, no habia nadie.\n\n"
            "[red]REGISTRO DEL EDIFICIO:[/red]\n"
            "El objeto que permitio verla fue "
            "retirado hace diecisiete anos.\n\n"
            "¿Que objeto no deberia existir?",
            title="EL OBJETO IMPOSIBLE",
            border_style="red"
        )
    )

    respuesta = Prompt.ask(
        "\nEscribe el nombre del objeto"
    ).lower().strip()

    if respuesta in ["espejo", "el espejo"]:
        registrar_evento(
            historial, "RESOLVIO_ACERTIJO_ESPEJO"
        )

        console.print(
            Panel(
                "La pared comienza a agrietarse.\n\n"
                "Detras de ella aparece un espejo.\n\n"
                "Tu reflejo permanece inmovil.\n"
                "Tu sigues respirando.\n\n"
                "Entonces, lentamente, "
                "el reflejo comienza a sonreir.\n\n"
                "[red]Tu no estas sonriendo.[/red]\n\n"
                "El cristal se rompe.\n"
                "El camino queda abierto.",
                title="EL REFLEJO",
                border_style="red"
            )
        )

        input("\nPresiona ENTER para continuar...")
        return True

    console.print(
        Panel(
            "RESPUESTA INCORRECTA.\n\n"
            "Una voz parece surgir "
            "desde el interior de las paredes.\n\n"
            "[italic]No todo lo que viste "
            "sigue existiendo.[/italic]\n\n"
            "[red]La puerta permanece cerrada.[/red]",
            title="RECUERDO RECHAZADO",
            border_style="red"
        )
    )

    input("\nPresiona ENTER para intentarlo de nuevo...")
    return False


def recorrer_laberinto(historial, nivel=0):
    """
    Funcion recursiva para explorar el laberinto.

    Cada llamada representa un nivel.
    True significa que el jugador encontro la salida.
    False significa que retrocedio.
    """

    while True:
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

            # Acertijo de la profundidad 1
            if nivel == 1:
                if "RESOLVIO_ACERTIJO_ESPEJO" not in historial:
                    if not acertijo_del_espejo(historial):
                        continue

            # Acertijo de la profundidad 2
            if nivel == 2:
                if "RESOLVIO_ACERTIJO_SILENCIO" not in historial:
                    if not acertijo_del_silencio(historial):
                        continue

            llego_al_final = recorrer_laberinto(
                historial, nivel + 1
            )

            if llego_al_final:
                return True

        else:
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
