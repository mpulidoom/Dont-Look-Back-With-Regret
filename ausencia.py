
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from arte_visual import mostrar_imagen
from memoria import registrar_evento
from capitulos import registrar_capitulo_actual
console = Console()


ESCENARIO_AUSENCIA = r"""
 __________________________________________
|                                          |
|             03:34 A.M.                   |
|                                          |
|     ________              ________       |
|    |        |            |        |      |
|    |   ?    |            |   ?    |      |
|    |        |            |        |      |
|    |____o___|            |___o____|      |
|                                          |
|                ______                    |
|               |      |                   |
|               |      |                   |
|               |______|                   |
|                                          |
|              .        .                  |
|__________________________________________|
"""


def explorar_ausencia(historial):
    """Busca a Annie en un edificio silencioso."""

    registrar_evento(historial, "ENTRO_AUSENCIA")

    registrar_capitulo_actual(
        "ausencia",
        historial
    )
    # Recuperamos las pistas ya descubiertas.
    examino_pasos = "BUSCO_PASOS" in historial
    examino_pared = "LEY0_PARED_AUSENCIA" in historial
    examino_silla = "EXAMINO_SILLA_VACIA" in historial

    while True:
        console.clear()

        console.print(
            "\n[bold bright_black]LA AUSENCIA[/bold bright_black]\n"
        )

        mostrar_imagen("ausencia", ancho=90, alto=35)

        console.print(
            "\n[dim]El silencio parece ocupar toda la habitacion.[/dim]"
        )
        console.print(
            "[dim]Por primera vez, deseas encontrarla.[/dim]"
        )

        console.print(
            Panel(
                ESCENARIO_AUSENCIA,
                title="CAPITULO V - LA AUSENCIA",
                border_style="bright_black"
            )
        )

        console.print(
            "\nEl edificio esta completamente silencioso."
        )

        console.print(
            "[dim]Por primera vez, no escuchas "
            "los pasos de nadie.[/dim]"
        )

        console.print("\n[1] Buscar el origen de los pasos")
        console.print("[2] Examinar las marcas de la pared")
        console.print("[3] Acercarse a la silla vacia")

        opciones = ["1", "2", "3"]

        pistas = (
            int(examino_pasos)
            + int(examino_pared)
            + int(examino_silla)
        )

        if pistas == 3:
            console.print("[4] Llamar a la figura")
            opciones.append("4")

        opcion = Prompt.ask(
            "\nQue deseas hacer?",
            choices=opciones
        )

        if opcion == "1":
            examino_pasos = True
            registrar_evento(historial, "BUSCO_PASOS")

            console.print(
                Panel(
                    "Caminas por el pasillo.\n\n"
                    "Intentas escuchar aquellos pasos "
                    "que antes te aterraban.\n\n"
                    "Te detienes.\n\n"
                    "No hay nadie detras de ti.\n\n"
                    "[italic]Sigues esperando que "
                    "alguien aparezca.[/italic]",
                    title="LOS PASOS",
                    border_style="bright_black"
                )
            )

        elif opcion == "2":
            examino_pared = True
            registrar_evento(
                historial, "LEY0_PARED_AUSENCIA"
            )

            console.print(
                Panel(
                    "En la pared encuentras "
                    "una frase escrita a mano:\n\n"
                    "[italic]Cuando estaba aqui, "
                    "no sabias que decir.[/italic]\n\n"
                    "Debajo hay otra frase:\n\n"
                    "[red]¿Y ahora que ya no esta?[/red]",
                    title="DOS FRASES",
                    border_style="red"
                )
            )

        elif opcion == "3":
            examino_silla = True
            registrar_evento(
                historial, "EXAMINO_SILLA_VACIA"
            )

            if "DESTRUYO_CARTA_PROPIA" in historial:
                mensaje = (
                    "La silla esta vacia.\n\n"
                    "Sobre el asiento encuentras "
                    "pequenos fragmentos de papel.\n\n"
                    "Reconoces tu letra.\n\n"
                    "[red]Creias haberlos destruido.[/red]"
                )

            elif "CONSERVO_CARTA_PROPIA" in historial:
                mensaje = (
                    "La silla esta vacia.\n\n"
                    "Buscas la carta que conservaste.\n\n"
                    "Todavia la tienes contigo.\n\n"
                    "Sin embargo, ya no sabes "
                    "a quien querias entregarsela."
                )

            else:
                mensaje = (
                    "La silla esta vacia.\n\n"
                    "Una marca en el suelo indica "
                    "que alguien la movio.\n\n"
                    "No recuerdas haber visto "
                    "a nadie sentado aqui."
                )

            console.print(
                Panel(
                    mensaje,
                    title="LA SILLA VACIA",
                    border_style="bright_black"
                )
            )

        elif opcion == "4":
            registrar_evento(
                historial, "BUSCO_A_ANNIE"
            )

            console.print(
                Panel(
                    "Te detienes en mitad del pasillo.\n\n"
                    "Intentas llamar a aquella figura.\n\n"
                    "Pronuncias un nombre que encontraste "
                    "escrito en la habitacion 304.\n\n"
                    "[bold]Annie.[/bold]\n\n"
                    "Esperas.\n\n"
                    "No hay respuesta.\n\n"
                    "[red]Esta vez eres tu "
                    "quien no quiere marcharse.[/red]",
                    title="NADIE RESPONDE",
                    border_style="red"
                )
            )

            input("\nPresiona ENTER para continuar...")
            return

        input("\nPresiona ENTER para continuar...")
