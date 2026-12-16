
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from arte_visual import mostrar_imagen
from memoria import registrar_evento
from capitulos import registrar_capitulo_actual
console = Console()

ESCENARIO = r"""
 ________________________________________
|                                        |
|                ______                  |
|               |      |                 |
|               |      |                 |
|               |______|                 |
|                                        |
|         ________________               |
|        |   ___    ___   |              |
|        |  (___)  (___)  |              |
|        |________________|              |
|             |      |                   |
|             |      |                   |
|                                        |
|          SILLA       SILLA             |
|________________________________________|
"""



def explorar_recuerdo(historial):
    """Primera escena de los recuerdos felices."""

    registrar_evento(historial, "ENTRO_RECUERDO")

    registrar_capitulo_actual(
        "recuerdo",
        historial
    )

    while True:
        console.clear()

        
        console.print(
            "\n[bold yellow]CUANDO TODAVIA ESTABAS AQUI[/bold yellow]\n"
        )

        mostrar_imagen(
            "recuerdo",
            ancho=90,
            alto=35
        )


        console.print(
            "\nLa luz entra por la ventana."
        )
        console.print(
            "[dim]No recuerdas haber estado aqui, "
            "pero el lugar te resulta familiar.[/dim]"
        )

        console.print("\n[1] Examinar las dos tazas")
        console.print("[2] Sentarse en la silla")
        console.print("[3] Observar la ventana")
        console.print("[4] Abandonar el recuerdo")

        opcion = Prompt.ask(
            "\nQue deseas hacer?",
            choices=["1", "2", "3", "4"]
        )

        if opcion == "1":
            registrar_evento(
                historial, "EXAMINO_TAZAS"
            )

            console.print(
                Panel(
                    "Una de las tazas esta vacia.\n\n"
                    "La otra conserva algo de calor.\n\n"
                    "Recuerdas que alguien siempre "
                    "esperaba a que terminaras "
                    "tu bebida.\n\n"
                    "[italic]No recuerdas quien.[/italic]",
                    title="DOS TAZAS",
                    border_style="yellow"
                )
            )

        elif opcion == "2":
            registrar_evento(
                historial, "SE_SENTO_RECUERDO"
            )

            console.print(
                Panel(
                    "Te sientas.\n\n"
                    "Durante un instante sientes "
                    "que alguien ocupa la silla "
                    "frente a ti.\n\n"
                    "No puedes ver su rostro.\n\n"
                    "Sin embargo, recuerdas "
                    "haber sido feliz aqui.\n\n"
                    "[red]Y recuerdas haberlo ocultado.[/red]",
                    title="UNA SENSACION FAMILIAR",
                    border_style="yellow"
                )
            )

        elif opcion == "3":
            registrar_evento(
                historial, "MIRO_VENTANA"
            )

            console.print(
                Panel(
                    "Al otro lado de la ventana "
                    "hay un jardin iluminado.\n\n"
                    "Una sombra se refleja "
                    "en el cristal junto a ti.\n\n"
                    "No puedes distinguir "
                    "su rostro.\n\n"
                    "Cuando vuelves a mirar, "
                    "el reflejo ha desaparecido.",
                    title="LA VENTANA",
                    border_style="yellow"
                )
            )

        elif opcion == "4":
            registrar_evento(
                historial, "SALIO_RECUERDO"
            )
            return

        input("\nPresiona ENTER para continuar...")
