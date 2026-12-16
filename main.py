from capitulos import guardar_capitulo, obtener_capitulo
from rich.console import Console
from guardado import guardar_partida, cargar_partida
from memoria import registrar_evento, crear_registro
from eventos import generar_evento
from arte_visual import mostrar_imagen
from pasillo import (
    explorar_pasillo,
    continuar_desde_laberinto,
    continuar_desde_recuerdo,
    continuar_desde_incendio,
    continuar_desde_ausencia,
    continuar_desde_palabras,
    continuar_desde_archivo,
    continuar_desde_conversacion
)

from rich.panel import Panel
from rich.prompt import Prompt
from arte import (
    HABITACION_304,
    HABITACION_304_V2,
    HABITACION_304_V3,
    ANNIE
)
console = Console()


def mostrar_menu():
    console.clear()

    """Presenta el menu principal y sus opciones al jugador."""
  
    titulo = """
    DON'T LOOK BACK
       WITH REGRET

          03:04
    """

    console.print(
        Panel(
            titulo,
            title="UN JUEGO DE TERROR PSICOLOGICO",
            border_style="red",
            padding=(2, 5)
        )
    )

   
    console.print("\n[1] Iniciar partida nueva")
    console.print("[2] Continuar partida")
    console.print("[3] Instrucciones")
    console.print("[4] Salir")

    opcion = Prompt.ask(
        "\nSelecciona una opcion",
        choices=["1", "2", "3", "4"]
    )

    return opcion


def mostrar_recuerdo_anterior():
    """Muestra un mensaje si existe una partida anterior."""

    datos = cargar_partida()

    if datos is None:
        return

    historial_anterior = datos.get("historial", [])

    if not isinstance(historial_anterior, list):
        historial_anterior = []

    if "LEYO_NOTA" in historial_anterior:
        console.print(
            Panel(
                "¿Por que sigues fingiendo que es la primera vez?",
                title="ALGUIEN TE RECUERDA",
                border_style="red"
            )
        )

    elif "RECOGIO_LLAVE" in historial_anterior:
        console.print(
            Panel(
                "Ya encontraste esa llave antes.",
                title="ALGUIEN TE RECUERDA",
                border_style="red"
            )
        )

    else:
        console.print(
            "[dim]Por un instante sientes que ya estuviste aqui.[/dim]"
        )

    input("\nPresiona ENTER para continuar...")



def iniciar_partida(datos_guardados=None):

    """Inicia o recupera una partida y administra la habitacion 304."""
  
    
    if datos_guardados is None:

        mostrar_recuerdo_anterior()

        nota_leida = False
        llave_recogida = False
        historial = []

        datos = {
            "nota_leida": False,
            "llave_recogida": False,
            "historial": [],
            "capitulo": "habitacion_304"
        }

        guardar_partida(datos)


    else:
        nota_leida = datos_guardados.get("nota_leida", False)
        llave_recogida = datos_guardados.get("llave_recogida", False)
        historial = datos_guardados.get("historial", [])

        console.print(
            Panel(
                "Has regresado a la habitacion 304.\n\n"
                "Algunas cosas todavia te resultan familiares.",
                title="RECUERDOS RECUPERADOS",
                border_style="cyan"
            )
        )

        input("\nPresiona ENTER para continuar...")

    
    while True:
        
        estado_habitacion = 1 + int(nota_leida) + int(llave_recogida)
        console.clear()
        
        
       
        console.print(
            "[bold bright_black]03:04 AM — HABITACION 304[/bold bright_black]"
        )

        
        if estado_habitacion == 1:
            mostrar_imagen("habitacion_304")

        elif estado_habitacion == 2:
            mostrar_imagen("habitacion_304_v2")

        else:
            if "ANNIE_DESAPARECIO_304" not in historial:
                mostrar_imagen("habitacion_304_v3")

                console.print(
                    "\n[red]Hay alguien sentado en la silla.[/red]"
                )
                console.print(
                    "[dim]Su cabello oculta completamente su rostro.[/dim]"
                )

                input("\nPresiona ENTER para acercarte...")

                registrar_evento(
                    historial,
                    "ANNIE_DESAPARECIO_304"
                )

                console.clear()

                console.print(
                    "\n[bold red]La silla esta vacia.[/bold red]"
                )
                console.print(
                    "[dim]No viste que se levantara.[/dim]"
                )

            mostrar_imagen("habitacion_304_v2")



        console.print(
            "\nDespiertas en una habitacion desconocida."
        )

        console.print(
            "[dim]No recuerdas como llegaste aqui.[/dim]"
        )

        console.print("\n[1] Examinar la nota")
        console.print("[2] Revisar debajo de la mesa")
        console.print("[3] Acercarse a la puerta")
        console.print("[4] Revisar inventario")
        console.print("[5] Regresar al menu")
        console.print("[6] Consultar registros de memoria")
        console.print("[7] Guardar partida")

        opcion = Prompt.ask(
            "\nQue deseas hacer?",
            choices=["1", "2", "3", "4", "5", "6", "7"]
        )

        if opcion == "1":
            nota_leida = True
            registrar_evento(historial, "LEYO_NOTA")
            console.print(
                Panel(
                    "NO ABRAS LA PUERTA.\n\n"
                    "NO CONFIES EN TUS RECUERDOS.\n\n"
                    "[bold red]NO ESCUCHES A ANNIE.[/bold red]",
                    title="NOTA ENCONTRADA",
                    border_style="red"
                )
            )

        elif opcion == "2":
            if llave_recogida:
                console.print(
                    "\n[yellow]Ya recogiste la llave.[/yellow]"
                )
            else:
                llave_recogida = True
                registrar_evento(historial, "RECOGIO_LLAVE")
                console.print(
                    "\n[green]Encuentras una llave oxidada.[/green]"
                )

        elif opcion == "3":
            if not llave_recogida:
                console.print(
                    "\n[yellow]La puerta esta cerrada.[/yellow]"
                )

            elif not nota_leida:
                console.print(
                    "\n[yellow]Algo te dice que deberias leer la nota.[/yellow]"
                )

            else:
                console.print(
                    "\n[red]Introduces la llave en la cerradura.[/red]"
                )
                console.print(
                    "\nEscuchas tres golpes desde el otro lado."
                )

                
                input("\nPresiona ENTER para abrir la puerta...")


                encuentro_annie()

                datos = {
                    "nota_leida": nota_leida,
                    "llave_recogida": llave_recogida,
                    "historial": historial
                }

                guardar_capitulo(datos, "pasillo")
                guardar_partida(datos)

                explorar_pasillo(historial)

                break



        
        elif opcion == "4":
            inventario = []

            if nota_leida:
                inventario.append("Nota misteriosa")

            if llave_recogida:
                inventario.append("Llave oxidada")

            console.print(
                Panel(
                    "\n".join(inventario)
                    if inventario else "Inventario vacio",
                    title="INVENTARIO",
                    border_style="cyan"
                )
            )

        elif opcion == "5":
            return

        elif opcion == "6":

            realidad, edificio = crear_registro(historial)

            console.print(
                Panel(
                    f"[green]REGISTRO REAL:[/green]\n"
                    f"{realidad}\n\n"
                    f"[red]REGISTRO DEL EDIFICIO:[/red]\n"
                    f"{edificio}",
                    title="ARCHIVO DE MEMORIA",
                    border_style="red"
                )
            )

            if realidad != edificio:
                console.print(
                    "\n[bold red]"
                    "ADVERTENCIA: LOS RECUERDOS NO COINCIDEN."
                    "[/bold red]"
                )


        elif opcion == "7":
            datos = {
                "nota_leida": nota_leida,
                "llave_recogida": llave_recogida,
                "historial": historial
            }
            guardar_capitulo(datos, "habitacion_304")
            guardar_partida(datos)

            console.print(
                Panel(
                    "Tus recuerdos han sido guardados.",
                    title="PARTIDA GUARDADA",
                    border_style="green"
                )
            )


        if opcion in ["1", "2", "3", "4"]:
            evento = generar_evento(historial)

            if evento is not None:
                console.print(
                    Panel(
                        evento,
                        title="ALGO HA CAMBIADO",
                        border_style="red"
                    )
                )

        input("\nPresiona ENTER para continuar...")

def mostrar_instrucciones():
    console.clear()

    console.print(
        Panel(
            "Explora las habitaciones y examina objetos.\n"
            "Tus decisiones afectaran la historia.\n\n"
            "Escribe el numero de la opcion que deseas elegir.",
            title="INSTRUCCIONES",
            border_style="cyan"
        )
    )

    input("\nPresiona ENTER para regresar...")

    """Explica los controles y las mecanicas basicas del videojuego."""
  


def encuentro_annie():
    console.clear()

    """Presenta el encuentro narrativo con Annie."""
  

    console.print("\n[bold red]AL FINAL DEL PASILLO[/bold red]\n")
    mostrar_imagen("annie", ancho=70, alto=35)

    console.print(
        "\nUna mujer permanece inmovil frente a ti."
    )

    console.print(
        "[dim]Su cabello le cubre completamente el rostro.[/dim]"
    )

    console.print(
        "\n[red]No puedes recordar quien es.[/red]"
    )

    input("\nPresiona ENTER para continuar...")

    console.print(
        "\nLa mujer inclina lentamente la cabeza."
    )

    console.print(
        "\n[red]Cuando parpadeas, ya no esta.[/red]"
    )

    console.print(
        "\n[italic]En el suelo hay una nota:[/italic]"
    )

    console.print(
        Panel(
            "NI SIQUIERA AHORA PUEDES RECONOCERME.",
            border_style="red"
        )
    )

    input("\nPresiona ENTER para continuar hacia el pasillo...")




def main():

    """Controla el menu principal y el flujo general del videojuego."""
  
    while True:

        datos_reinicio = cargar_partida()

        if datos_reinicio is not None:
            if datos_reinicio.get("reinicio_annie_pendiente", False):

                datos_reinicio["reinicio_annie_pendiente"] = False
                guardar_partida(datos_reinicio)

                console.clear()

                console.print(
                    Panel(
                        "Abres los ojos.\n\n"
                        "El reloj vuelve a marcar las 03:04 AM.\n\n"
                        "Estas otra vez en la habitacion 304.\n\n"
                        "[red]Pero recuerdas que Annie "
                        "se enfado contigo.[/red]",
                        title="EL CICLO COMIENZA DE NUEVO",
                        border_style="red"
                    )
                )

                input("\nPresiona ENTER para despertar...")

                iniciar_partida(datos_reinicio)
                continue

        opcion = mostrar_menu()


        if opcion == "1":
            iniciar_partida()

        elif opcion == "2":
            datos = cargar_partida()

            if datos is None:
                console.print(
                    Panel(
                        "No existe ninguna partida guardada.",
                        title="SIN RECUERDOS",
                        border_style="yellow"
                    )
                )
                input("\nPresiona ENTER para continuar...")

            else:
                if datos.get("partida_terminada", False):

                    final = datos.get("final_obtenido", "")

                    if final == "arrepentimiento":
                        nombre_final = "EL ARREPENTIMIENTO"

                    elif final == "aceptacion":
                        nombre_final = "APRENDER A DEJAR IR"

                    else:
                        nombre_final = "DESCONOCIDO"

                    console.print(
                        Panel(
                            "Esta historia ya ha terminado.\n\n"
                            f"Final obtenido: {nombre_final}\n\n"
                            "Puedes iniciar una nueva partida "
                            "para descubrir otro desenlace.",
                            title="RECUERDOS COMPLETADOS",
                            border_style="cyan"
                        )
                    )

                    input("\nPresiona ENTER para continuar...")

                else:
                    capitulo = obtener_capitulo(datos)
                    historial = datos.get("historial", [])

                    if capitulo == "habitacion_304":
                        iniciar_partida(datos)

                    elif capitulo == "pasillo":
                        console.print(
                            Panel(
                                "Recuerdas haber abierto la puerta 304.\n\n"
                                "El pasillo vuelve a extenderse frente a ti.",
                                title="RECUERDOS RECUPERADOS",
                                border_style="cyan"
                            )
                        )

                        input("\nPresiona ENTER para continuar...")
                        explorar_pasillo(historial)

                    elif capitulo == "laberinto":
                        console.print(
                            Panel(
                                "El laberinto sigue esperandote.",
                                title="REGRESO AL LABERINTO",
                                border_style="red"
                            )
                        )

                        input("\nPresiona ENTER para continuar...")
                        continuar_desde_laberinto(historial)

                    elif capitulo == "recuerdo":
                        console.print(
                            Panel(
                                "Frente a ti hay una mesa.\n"
                                "Sobre ella descansan dos tazas.",
                                title="UN RECUERDO RECUPERADO",
                                border_style="yellow"
                            )
                        )

                        input("\nPresiona ENTER para continuar...")
                        continuar_desde_recuerdo(historial)

                    elif capitulo == "incendio":
                        console.print(
                            Panel(
                                "El aire vuelve a oler a humo.\n\n"
                                "No encuentras ninguna llama.",
                                title="REGRESO AL INCENDIO",
                                border_style="red"
                            )
                        )

                        input("\nPresiona ENTER para continuar...")
                        continuar_desde_incendio(historial)

                    elif capitulo == "ausencia":
                        console.print(
                            Panel(
                                "El edificio esta completamente silencioso.\n\n"
                                "Ahora recorres los pasillos buscando a Annie.",
                                title="REGRESO A LA AUSENCIA",
                                border_style="red"
                            )
                        )

                        input("\nPresiona ENTER para continuar...")
                        continuar_desde_ausencia(historial)

                    elif capitulo == "palabras":
                        console.print(
                            Panel(
                                "Sobre una mesa descansa una grabadora.\n\n"
                                "Hay palabras que nunca conseguiste decir.",
                                title="REGRESO A LAS PALABRAS",
                                border_style="yellow"
                            )
                        )

                        input("\nPresiona ENTER para continuar...")
                        continuar_desde_palabras(historial)

                    elif capitulo == "archivo_annie":
                        console.print(
                            Panel(
                                "Tres expedientes permanecen frente a ti.\n\n"
                                "Hay algo que todavia necesitas comprender.",
                                title="REGRESO AL ARCHIVO DE ANNIE",
                                border_style="red"
                            )
                        )

                        input("\nPresiona ENTER para continuar...")
                        continuar_desde_archivo(historial)

                    elif capitulo == "conversacion":
                        console.print(
                            Panel(
                                "Annie permanece sentada frente a ti.\n"
                                "Su rostro sigue oculto.\n\n"
                                "Todavia tienes preguntas que hacerle.",
                                title="EL ULTIMO ENCUENTRO",
                                border_style="red"
                            )
                        )

                        input("\nPresiona ENTER para continuar...")
                        continuar_desde_conversacion(historial)

                    else:
                        console.print(
                            Panel(
                                "Tu partida esta guardada en un capitulo "
                                "que todavia no podemos recuperar.",
                                title="UBICACION NO DISPONIBLE",
                                border_style="yellow"
                            )
                        )

                        input("\nPresiona ENTER para continuar...")

        elif opcion == "3":
            mostrar_instrucciones()

        elif opcion == "4":
            console.print("\n[red]Hasta pronto...[/red]")
            break


if __name__ == "__main__":
    main()

