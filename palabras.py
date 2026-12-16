
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from arte_visual import mostrar_imagen
from memoria import registrar_evento
from capitulos import registrar_capitulo_actual
console = Console()

SALA = r"""
 _________________________________________
|                                         |
|          03 : 41                        |
|          _______                        |
|         |       |                       |
|         |_______|                       |
|                                         |
|      _________       __________         |
|     |         |     |          |        |
|     |  SILLA  |     | GRABADORA|        |
|     |_________|     |__________|        |
|                                         |
|                 ______                  |
|                |      |                 |
|                |______|                 |
|_________________________________________|
"""


def explorar_palabras(historial):
    """Explora una escena del pasado y toma una decision."""

    registrar_evento(historial, "ENTRO_SALA_PALABRAS")

    registrar_capitulo_actual(
        "palabras",
        historial
    )
    
    reloj_visto = "EXAMINO_RELOJ" in historial
    abrigo_visto = "EXAMINO_ABRIGO" in historial

    while True:
        console.clear()

        console.print(
            "\n[bold cyan]LAS PALABRAS QUE NUNCA DIJISTE[/bold cyan]\n"
        )

        mostrar_imagen("palabras", ancho=90, alto=35)

        console.print(
            "\n[dim]Hay palabras que nunca llegaron a pronunciarse.[/dim]"
        )

        console.print(
            Panel(
                SALA,
                title="LAS PALABRAS QUE NO DIJISTE",
                border_style="yellow"
            )
        )

        console.print(
            "\nLa sala parece tranquila."
        )

        console.print(
            "[dim]En el aire hay un olor familiar "
            "que no consigues identificar.[/dim]"
        )

        console.print("\n[1] Examinar el reloj")
        console.print("[2] Examinar el abrigo")

        opciones = ["1", "2"]

        if reloj_visto and abrigo_visto:
            console.print("[3] Encender la grabadora")
            opciones.append("3")

        opcion = Prompt.ask(
            "\nQue deseas hacer?",
            choices=opciones
        )

        if opcion == "1":
            reloj_visto = True
            registrar_evento(historial, "EXAMINO_RELOJ")

            console.print(
                Panel(
                    "Las agujas marcan las 03:04.\n\n"
                    "Intentas moverlas, pero no ceden.\n\n"
                    "En la parte trasera hay una frase:\n\n"
                    "[italic]Siempre decias "
                    "que habria otro momento.[/italic]",
                    title="EL RELOJ",
                    border_style="yellow"
                )
            )

        elif opcion == "2":
            abrigo_visto = True
            registrar_evento(historial, "EXAMINO_ABRIGO")

            if "DESTRUYO_CARTA_PROPIA" in historial:
                detalle = (
                    "En su bolsillo encuentras "
                    "un pequeno trozo de papel.\n\n"
                    "Reconoces tu propia letra."
                )

            elif "CONSERVO_CARTA_PROPIA" in historial:
                detalle = (
                    "Instintivamente buscas "
                    "la carta que conservaste.\n\n"
                    "Por primera vez deseas "
                    "que alguien pueda leerla."
                )

            else:
                detalle = (
                    "El abrigo conserva "
                    "un perfume casi imperceptible.\n\n"
                    "No recuerdas a quien pertenecia."
                )

            console.print(
                Panel(
                    "El abrigo es demasiado pequeno "
                    "para ti.\n\n" + detalle,
                    title="EL ABRIGO",
                    border_style="yellow"
                )
            )

        elif opcion == "3":
            registrar_evento(
                historial, "ENCENDIO_GRABADORA"
            )

            console.print(
                Panel(
                    "Presionas el boton de reproduccion.\n\n"
                    "Escuchas interferencia.\n\n"
                    "Despues, el sonido de dos "
                    "personas sentadas a una mesa.\n\n"
                    "Una de ellas parece esperar "
                    "una respuesta.\n\n"
                    "Reconoces tu propio silencio.\n\n"
                    "[red]No consigues recordar "
                    "ninguna de las voces.[/red]",
                    title="LA GRABACION",
                    border_style="red"
                )
            )

            console.print(
                "\n[1] Admitir que tenias miedo "
                "de expresar tus sentimientos"
            )
            console.print(
                "[2] Insistir en que no recuerdas "
                "lo que sucedio"
            )

            decision = Prompt.ask(
                "\nQue piensas?",
                choices=["1", "2"]
            )

            if decision == "1":
                registrar_evento(
                    historial, "ADMITIO_SU_MIEDO"
                )

                console.print(
                    Panel(
                        "No sabes a quien esperabas "
                        "responder.\n\n"
                        "Pero recuerdas haber querido "
                        "decir algo importante.\n\n"
                        "Y recuerdas el miedo "
                        "que te impidio hacerlo.",
                        title="UN RECUERDO",
                        border_style="cyan"
                    )
                )

            else:
                registrar_evento(
                    historial, "NEGO_RECUERDO"
                )

                console.print(
                    Panel(
                        "Te convences de que "
                        "no puedes recordar nada.\n\n"
                        "La grabadora se detiene.\n\n"
                        "En la pantalla aparece:\n\n"
                        "[red]ARCHIVO INTERRUMPIDO.[/red]",
                        title="REGISTRO PERDIDO",
                        border_style="red"
                    )
                )

            input("\nPresiona ENTER para continuar...")
            return

        input("\nPresiona ENTER para continuar...")
