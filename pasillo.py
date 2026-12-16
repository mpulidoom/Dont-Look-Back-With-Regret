from finales import mostrar_final
from conversacion import conversar_con_annie
from archivo_annie import explorar_archivo
from palabras import explorar_palabras
from ausencia import explorar_ausencia
from recuerdo import explorar_recuerdo
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from laberinto import explorar_laberinto
from apariciones import mostrar_aparicion
from memoria import registrar_evento
from habitacion303 import explorar_habitacion_303
from incendio import explorar_incendio
from arte_visual import mostrar_imagen
console = Console()


PASILLO_ASCII = r"""
 __________________________________________
|                                          |
|     __________         __________       |
|    |          |       |          |      |
|    |   301    |       |   303    |      |
|    |          |       |          |      |
|    |      o   |       |      o   |      |
|    |__________|       |__________|      |
|                                          |
|          .                    .          |
|              .          .                |
|                  ||                      |
|                 _||_                     |
|__________________________________________|
"""


def explorar_pasillo(historial):
    """Permite explorar el pasillo del edificio."""

    cuadro_examinado = False
    puerta_303_examinada = False

    while True:
        console.clear()

        
        console.print(
            "\n[bold bright_black]PASILLO DEL TERCER PISO[/bold bright_black]\n"
        )

        mostrar_imagen(
            "pasillo",
            ancho=90,
            alto=35
        )


        console.print(
            "\n[dim]El aire huele a madera humeda.[/dim]"
        )

        console.print(
            "Detras de ti, la puerta 304 se cierra sola."
        )

        console.print(
            "\n[red]En el extremo del pasillo "
            "hay una figura inmovil.[/red]"
        )

        console.print("\n[1] Examinar el cuadro")
        console.print("[2] Acercarse a la puerta 303")
        console.print("[3] Observar la figura")
        console.print("[4] Regresar al menu principal")
        console.print("[5] Explorar el corredor oscuro")

        opcion = Prompt.ask(
            "\nQue deseas hacer?",
            choices=["1", "2", "3", "4", "5"]
        )

        if opcion == "1":
            if not cuadro_examinado:
                cuadro_examinado = True

                registrar_evento(
                    historial, "EXAMINO_CUADRO"
                )

                console.print(
                    Panel(
                        "El cuadro muestra a una pareja.\n\n"
                        "El rostro del hombre esta intacto.\n"
                        "El de la mujer ha sido borrado.\n\n"
                        "[red]No recuerdas cuando "
                        "se tomo esa fotografia.[/red]",
                        title="UNA FOTOGRAFIA",
                        border_style="red"
                    )
                )
            else:
                console.print(
                    "[dim]La fotografia sigue igual.[/dim]"
                )

        elif opcion == "2":
            if not puerta_303_examinada:
                puerta_303_examinada = True

                registrar_evento(
                    historial, "EXAMINO_PUERTA_303"
                )

                console.print(
                    Panel(
                        "La puerta 303 esta entreabierta.\n\n"
                        "Del otro lado escuchas una risa.\n\n"
                        "Hay algo inquietantemente familiar en ella.\n\n"
                        "Intentas recordar donde la escuchaste antes, "
                        "pero tu mente permanece en blanco.\n\n"
                        "[red]La risa se detiene "
                        "cuando te acercas.[/red]",

                        title="HABITACION 303",
                        border_style="red"
                    )
                )
            else:
                console.print(
                    "[yellow]La puerta ya no esta "
                    "entreabierta.[/yellow]"
                )


            entrar = Prompt.ask(
                "\nDeseas entrar a la habitacion 303?",
                choices=["s", "n"],
                default="n"
            )

            if entrar == "s":
                explorar_habitacion_303(historial)


        elif opcion == "3":
            registrar_evento(
                historial, "OBSERVO_FIGURA"
            )

           
            if "CONSERVO_CARTA_PROPIA" in historial:
                mensaje_annie = (
                    "La figura observa tu bolsillo.\n\n"
                    "Extiende una mano, pero se detiene.\n\n"
                    "Por un instante parece querer acercarse.\n\n"
                    "[red]Entonces retrocede y desaparece.[/red]"
                )

            elif "DESTRUYO_CARTA_PROPIA" in historial:
                mensaje_annie = (
                    "La figura permanece inmovil.\n\n"
                    "Pequenos fragmentos de papel "
                    "caen desde sus manos.\n\n"
                    "Reconoces tu propia letra.\n\n"
                    "[red]Los fragmentos desaparecen "
                    "antes de tocar el suelo.[/red]"
                )

            elif "LEYO_CARTA_303" in historial:
                mensaje_annie = (
                    "La figura sostiene una carta.\n\n"
                    "Es la misma que encontraste "
                    "sobre la cama.\n\n"
                    "[red]Parpadeas. Ya no esta.[/red]"
                )

            else:
                mensaje_annie = (
                    "La figura levanta lentamente "
                    "la cabeza.\n\n"
                    "Su rostro permanece oculto.\n\n"
                    "[red]Parpadeas. El pasillo "
                    "esta vacio.[/red]"
                )


            
            console.print(
                Panel(
                    mensaje_annie,
                    title="ANNIE",
                    border_style="red"
                )
            )


        elif opcion == "4":
            return

        
        elif opcion == "5":
            completo_laberinto = explorar_laberinto(historial)

            if completo_laberinto:
                explorar_recuerdo(historial)
                explorar_incendio(historial)
                explorar_ausencia(historial)
                explorar_palabras(historial)
                explorar_archivo(historial)
                conversar_con_annie(historial)
                mostrar_final(historial)
                return



        # Annie puede manifestarse durante la exploracion.
        if opcion in ["1", "2", "3"]:
            mostrar_aparicion(
                historial,
                "pasillo",
                probabilidad=0.25
            )



        input("\nPresiona ENTER para continuar...")

def continuar_desde_laberinto(historial):
    """Continua la historia desde el laberinto."""

    completo_laberinto = explorar_laberinto(historial)

    if completo_laberinto:
        explorar_recuerdo(historial)
        explorar_incendio(historial)
        explorar_ausencia(historial)
        explorar_palabras(historial)
        explorar_archivo(historial)

    if not conversar_con_annie(historial):
        return

    from capitulos import registrar_capitulo_actual

    registrar_capitulo_actual("pasillo", historial)
    explorar_pasillo(historial)


def continuar_desde_recuerdo(historial):
    """Continua la historia desde el recuerdo de las dos tazas."""

    explorar_recuerdo(historial)
    explorar_incendio(historial)
    explorar_ausencia(historial)
    explorar_palabras(historial)
    explorar_archivo(historial)

    if not conversar_con_annie(historial):
        return

    mostrar_final(historial)


def continuar_desde_incendio(historial):
    """Continua la historia desde el capitulo del incendio."""

    explorar_incendio(historial)
    explorar_ausencia(historial)
    explorar_palabras(historial)
    explorar_archivo(historial)

    if not conversar_con_annie(historial):
        return

    mostrar_final(historial)


def continuar_desde_ausencia(historial):
    """Continua la historia desde el capitulo de la ausencia."""

    explorar_ausencia(historial)
    explorar_palabras(historial)
    explorar_archivo(historial)

    if not conversar_con_annie(historial):
        return

    mostrar_final(historial)


def continuar_desde_palabras(historial):
    """Continua la historia desde la sala de las palabras."""

    explorar_palabras(historial)
    explorar_archivo(historial)

    if not conversar_con_annie(historial):
        return

    mostrar_final(historial)


def continuar_desde_archivo(historial):
    """Continua la historia desde el Archivo de Annie."""

    explorar_archivo(historial)

    if not conversar_con_annie(historial):
        return

    mostrar_final(historial)


def continuar_desde_conversacion(historial):
    """Continua la historia desde el encuentro final con Annie."""

    if not conversar_con_annie(historial):
        return

    mostrar_final(historial)

