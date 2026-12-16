
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from arte_visual import mostrar_imagen
from memoria import registrar_evento
from capitulos import registrar_capitulo_actual
console = Console()

ESCENARIO_INCENDIO = r"""
 __________________________________________
|                                          |
|       .                 .                |
|           ______________                 |
|          |              |                |
|          |    ?????     |                |
|          |       o      |                |
|          |______________|                |
|                                          |
|      ___                    ______       |
|     /___\                  |      |      |
|     \___/                  |______|      |
|                                          |
|         .             .                  |
|__________________________________________|
"""

def explorar_incendio(historial):
    """Explora un recuerdo ambiguo relacionado con el fuego."""

    registrar_evento(historial, "ENTRO_INCENDIO")

    registrar_capitulo_actual(
        "incendio",
        historial
    )

    taza_examinada = "EXAMINO_TAZA_CENIZAS" in historial
    pared_examinada = "EXAMINO_PARED_QUEMADA" in historial
    puerta_examinada = "EXAMINO_PUERTA_INCENDIO" in historial
    while True:
        console.clear()

        console.print(
            "\n[bold red]EL INCENDIO[/bold red]\n"
        )

        mostrar_imagen("incendio", ancho=90, alto=35)

        
        console.print(
            "\n[dim]Las llamas se extienden por las paredes.[/dim]"
        )
        console.print(
            "[dim]Pero no sientes calor. No escuchas el fuego.[/dim]"
        )
        console.print(
            "[red]No sabes si estas recordando algo "
            "o presenciando una mentira.[/red]"
        )


        console.print(
            "\n[bold red]CAPITULO IV - LO QUE CONSUMIO EL FUEGO[/bold red]\n"
        )

        
        console.print(
            "\nEl aire huele a humo."
        )
        console.print(
            "[dim]Parpadeas. Por un instante, "
            "las llamas desaparecen.[/dim]"
        )
        console.print(
            "[dim]Cuando vuelves a mirar, "
            "las paredes siguen ardiendo.[/dim]"
        )


        console.print("\n[1] Examinar la taza")
        console.print("[2] Inspeccionar la pared")
        console.print("[3] Examinar la puerta")

        pistas = sum([
            taza_examinada,
            pared_examinada,
            puerta_examinada
        ])

        opciones = ["1", "2", "3"]

        if pistas == 3:
            console.print("[4] Atravesar la puerta")
            opciones.append("4")

        opcion = Prompt.ask(
            "\nQue deseas hacer?",
            choices=opciones
        )

        if opcion == "1":
            taza_examinada = True
            registrar_evento(
                historial, "EXAMINO_TAZA_CENIZAS"
            )

            console.print(
                Panel(
                    "Recoges la taza del suelo.\n\n"
                    "Esta intacta y todavia esta tibia.\n\n"
                    "Recuerdas haber dejado dos tazas "
                    "sobre una mesa.\n\n"
                    "[red]Pero ahora solo hay una.[/red]",
                    title="LA TAZA",
                    border_style="yellow"
                )
            )

        elif opcion == "2":
            pared_examinada = True
            registrar_evento(
                historial, "EXAMINO_PARED_QUEMADA"
            )

            console.print(
                Panel(
                    "La pared parece carbonizada.\n\n"
                    "Pasas los dedos sobre ella.\n\n"
                    "No hay hollin.\n\n"
                    "La pintura esta fria e intacta.\n\n"
                    "[red]Entonces, ¿que estas viendo?[/red]",
                    title="LA PARED",
                    border_style="red"
                )
            )

        elif opcion == "3":
            puerta_examinada = True
            registrar_evento(
                historial, "EXAMINO_PUERTA_INCENDIO"
            )

            console.print(
                Panel(
                    "En la puerta hay una placa metalica.\n\n"
                    "REGISTRO DE INCIDENTES:\n"
                    "NINGUN INCENDIO REPORTADO.\n\n"
                    "Debajo aparece una frase "
                    "escrita a mano:\n\n"
                    "[italic]No fue el edificio "
                    "lo que perdiste.[/italic]",
                    title="REGISTRO INCOMPLETO",
                    border_style="red"
                )
            )

        elif opcion == "4":
            registrar_evento(
                historial, "SALIO_INCENDIO"
            )

            console.print(
                Panel(
                    "Abres la puerta.\n\n"
                    "Al otro lado no hay fuego.\n\n"
                    "Tampoco hay nadie esperando.\n\n"
                    "Por primera vez, el silencio "
                    "te resulta insoportable.",
                    title="DESPUES DEL FUEGO",
                    border_style="bright_black"
                )
            )

            input("\nPresiona ENTER para continuar...")
            return

        input("\nPresiona ENTER para continuar...")
