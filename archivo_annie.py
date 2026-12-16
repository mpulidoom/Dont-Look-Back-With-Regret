
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from arte_visual import mostrar_imagen
from memoria import registrar_evento
from capitulos import registrar_capitulo_actual
console = Console()

ARCHIVO_ASCII = r"""
 __________________________________________
|                                          |
|          ARCHIVO DE RECUERDOS            |
|                                          |
|      ______      ______      ______      |
|     |      |    |      |    |      |     |
|     |  01  |    |  02  |    |  03  |     |
|     |______|    |______|    |______|     |
|                                          |
|               __________                 |
|              |          |                |
|              |    ?     |                |
|              |__________|                |
|                                          |
|__________________________________________|
"""


def explorar_archivo(historial):
    """Reconstruye fragmentos de una relacion olvidada."""

    registrar_evento(historial, "ENTRO_ARCHIVO_ANNIE")

    registrar_capitulo_actual(
        "archivo_annie",
        historial
    )
    recuerdos = [
        (
            "Una tarde cualquiera",
            "Recuerdas una tarde luminosa.\n\n"
            "Alguien caminaba a tu lado.\n"
            "No recuerdas su rostro.\n\n"
            "Recuerdas que querias tomar su mano,\n"
            "pero decidiste mantener las tuyas "
            "en los bolsillos."
        ),
        (
            "Una despedida",
            "Alguien se detuvo frente a ti.\n\n"
            "Esperaba que dijeras algo.\n\n"
            "Recuerdas haber respondido con frialdad.\n\n"
            "No recuerdas sus palabras.\n"
            "Solo recuerdas el espacio que quedo "
            "cuando se marcho."
        ),
        (
            "Lo que ocultaste",
            "Encuentras una fotografia doblada.\n\n"
            "Tu figura aparece claramente.\n"
            "La otra persona es imposible de distinguir.\n\n"
            "En el reverso, con tu letra, dice:\n\n"
            "[italic]La amaba. Nunca se lo dije.[/italic]"
        )
    ]

    eventos = [
        "FRAGMENTO_01",
        "FRAGMENTO_02",
        "FRAGMENTO_03"
    ]

    while True:
        console.clear()

        console.print(
            "\n[bold red]EL ARCHIVO DE ANNIE[/bold red]\n"
        )

        mostrar_imagen("archivo_annie", ancho=90, alto=35)

        console.print(
            "\n[dim]Los documentos parecen contradecir tus recuerdos.[/dim]"
        )

        encontrados = sum(
            evento in historial for evento in eventos
        )

        console.print(
            Panel(
                ARCHIVO_ASCII,
                title="LO QUE NUNCA SUPISTE DECIR",
                border_style="bright_black"
            )
        )

        console.print(
            f"\nFragmentos recuperados: {encontrados}/3"
        )

        console.print("\n[1] Examinar archivo 01")
        console.print("[2] Examinar archivo 02")
        console.print("[3] Examinar archivo 03")

        opciones = ["1", "2", "3"]

        if encontrados == 3:
            console.print("[4] Abrir el expediente final")
            opciones.append("4")

        opcion = Prompt.ask(
            "\nQue deseas hacer?",
            choices=opciones
        )

        if opcion in ["1", "2", "3"]:
            indice = int(opcion) - 1
            titulo, contenido = recuerdos[indice]

            registrar_evento(
                historial, eventos[indice]
            )

            console.print(
                Panel(
                    contenido,
                    title=titulo.upper(),
                    border_style="yellow"
                )
            )

        elif opcion == "4":
            registrar_evento(
                historial, "DESCUBRIO_SU_AMOR"
            )

            if "ADMITIO_SU_MIEDO" in historial:
                introduccion = (
                    "Recuerdas que tenias miedo "
                    "de demostrar lo que sentias.\n\n"
                )

            elif "NEGO_RECUERDO" in historial:
                introduccion = (
                    "Intentas rechazar lo que estas leyendo.\n\n"
                    "Pero reconoces tu propia letra.\n\n"
                )

            else:
                introduccion = (
                    "Los fragmentos comienzan "
                    "a cobrar sentido.\n\n"
                )

            console.print(
                Panel(
                    introduccion
                    + "La mujer de los recuerdos "
                    "no era una desconocida.\n\n"
                    "La amabas.\n\n"
                    "No sabes cuando comenzo "
                    "ni como termino todo.\n\n"
                    "Pero recuerdas las veces "
                    "que elegiste callar.\n\n"
                    "[red]Y recuerdas que ahora "
                    "ya no esta.[/red]",
                    title="EXPEDIENTE FINAL",
                    border_style="red"
                )
            )

            input("\nPresiona ENTER para continuar...")
            return

        input("\nPresiona ENTER para continuar...")
