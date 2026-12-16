
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from arte_visual import mostrar_imagen
from memoria import registrar_evento, crear_registro

console = Console()

HABITACION_303 = r"""
 ______________________________________
|                                      |
|       HABITACION 303                 |
|                                      |
|      ________________________        |
|     |                        |       |
|     |       __________       |       |
|     |      |          |      |       |
|     |      |  CARTA   |      |       |
|     |      |__________|      |       |
|     |________________________|       |
|                                      |
|           ______________             |
|          |              |            |
|          |    ESPEJO    |            |
|          |______________|            |
|                                      |
|______________________________________|
"""

def explorar_habitacion_303(historial):
    """Explora la habitacion 303 y sus recuerdos."""
    
    armario_revisado = "ABRIO_ARMARIO_303" in historial
    
    carta_decidida = (
        "CONSERVO_CARTA_PROPIA" in historial
        or "DESTRUYO_CARTA_PROPIA" in historial
    )
    while True:
        console.clear()

        console.print(
            "\n[bold bright_black]03:07 AM - HABITACION 303[/bold bright_black]\n"
        )
        
        from pathlib import Path

        ruta_imagen = (
            Path(__file__).resolve().parent
            / "imagenes"
            / "HABITACION_303.png"
        )

        if ruta_imagen.is_file():
            mostrar_imagen("habitacion_303", ancho=70, alto=35)
        else:
            console.print(
                Panel(
                    HABITACION_303,
                    border_style="bright_black"
                )
            )


        console.print(
            "\nLa habitacion parece abandonada."
        )

        console.print(
            "[dim]Sin embargo, la cama esta "
            "perfectamente tendida.[/dim]"
        )

        console.print("\n[1] Leer la carta")
        console.print("[2] Examinar el espejo")
        console.print("[3] Revisar el armario")
        console.print("[4] Consultar registros del edificio")
        console.print("[5] Regresar al pasillo")
                
        
        opciones = ["1", "2", "3", "4", "5"]

        if armario_revisado:
            console.print("[6] Revisar el bolsillo del abrigo")
            opciones.append("6")

        opcion = Prompt.ask(
            "\nQue deseas hacer?",
            choices=opciones
        )


        if opcion == "1":
            registrar_evento(historial, "LEYO_CARTA_303")

            console.print(
                Panel(
                    "No se cuanto tiempo mas podre "
                    "seguir esperando.\n\n"
                    "A veces siento que me miras "
                    "sin verme realmente.\n\n"
                    "Quisiera que, aunque fuera una vez, "
                    "me dijeras lo que sientes.\n\n"
                    "[red]La carta no tiene firma.[/red]",
                    title="UNA CARTA SIN TERMINAR",
                    border_style="red"
                )
            )

        elif opcion == "2":
            registrar_evento(historial, "MIRO_ESPEJO_303")

            console.print(
                Panel(
                    "Te acercas al espejo.\n\n"
                    "Tu reflejo tarda un instante "
                    "en imitar tus movimientos.\n\n"
                    "Detras de ti aparece la silueta "
                    "de una mujer.\n\n"
                    "Te das la vuelta.\n\n"
                    "[red]No hay nadie.[/red]",
                    title="EL REFLEJO",
                    border_style="red"
                )
            )

        elif opcion == "3":
            registrar_evento(historial, "ABRIO_ARMARIO_303")
            armario_revisado = True
            console.print(
                Panel(
                    
                    "Dentro del armario hay dos abrigos.\n\n"
                    "Uno parece de tu talla.\n"
                    "El otro es demasiado pequeno.\n\n"
                    "Ambos estan cubiertos de polvo, "
                    "excepto por las mangas.\n\n"
                    "Al examinar uno de los abrigos, "
                    "notas que algo sobresale "
                    "de su bolsillo.\n\n"
                    "[red]Parece ser un sobre antiguo.[/red]",

                    title="EL ARMARIO",
                    border_style="red"
                )
            )

        
        elif opcion == "4":
            realidad, edificio = crear_registro(historial)

            console.print(
                Panel(
                    f"[green]TU RECUERDO:[/green]\n"
                    f"{realidad}\n\n"
                    f"[red]REGISTRO DEL EDIFICIO:[/red]\n"
                    f"{edificio}",
                    title="EXPEDIENTE 303",
                    border_style="red"
                )
            )

            if realidad != edificio:
                console.print(
                    "\n[bold red]"
                    "ADVERTENCIA: LOS REGISTROS NO COINCIDEN."
                    "[/bold red]"
                )

        elif opcion == "5":
            return

        elif opcion == "6":

            if carta_decidida:
                console.print(
                    "[dim]Ya decidiste que hacer con la carta.[/dim]"
                )

            else:
                console.print(
                    Panel(
                        "Encuentras un sobre en el bolsillo.\n\n"
                        "Reconoces la letra. Es la tuya.\n\n"
                        "Quise decirte tantas cosas, "
                        "pero siempre guarde silencio.\n\n"
                        "No hay nombre de destinatario.\n"
                        "La carta nunca fue entregada.",
                        title="LA CARTA OLVIDADA",
                        border_style="red"
                    )
                )

                console.print("\n[1] Conservar la carta")
                console.print("[2] Destruir la carta")

                decision = Prompt.ask(
                    "\nQue decides hacer?",
                    choices=["1", "2"]
                )

                if decision == "1":
                    registrar_evento(
                        historial,
                        "CONSERVO_CARTA_PROPIA"
                    )

                    console.print(
                        "\n[cyan]Guardas la carta cuidadosamente.[/cyan]"
                    )

                else:
                    registrar_evento(
                        historial,
                        "DESTRUYO_CARTA_PROPIA"
                    )

                    console.print(
                        "\n[red]Rompes la carta en pequenos pedazos.[/red]"
                    )

                carta_decidida = True


        input("\nPresiona ENTER para continuar...")
