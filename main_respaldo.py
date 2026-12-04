
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt

console = Console()


def mostrar_menu():
    console.clear()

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

    console.print("\n[1] Iniciar partida")
    console.print("[2] Instrucciones")
    console.print("[3] Salir")

    opcion = Prompt.ask(
        "\nSelecciona una opcion",
        choices=["1", "2", "3"]
    )

    return opcion

def iniciar_partida():
    nota_leida = False
    llave_recogida = False

    habitacion = r"""
    ___________________________________________
   |                                           |
   |              HABITACION 304               |
   |                                           |
   |                 __________                |
   |                |          |               |
   |                |   304    |               |
   |                |       o  |               |
   |                |          |               |
   |                |__________|               |
   |                                           |
   |       ______________                      |
   |      |              |                     |
   |      |______________|                     |
   |         |        |                        |
   |_________|________|________________________|
    """

    while True:
        console.clear()

        console.print(
            Panel(
                habitacion,
                title="03:04 AM",
                border_style="bright_black"
            )
        )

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

        opcion = Prompt.ask(
            "\nQue deseas hacer?",
            choices=["1", "2", "3", "4", "5"]
        )

        if opcion == "1":
            nota_leida = True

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

                input("\nPresiona ENTER para abrir...")
                encuentro_annie()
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

        input("\nPresiona ENTER para continuar...")

    console.clear()

    console.print(
        Panel(
            "Despiertas en el suelo de una habitacion.\n\n"
            "No recuerdas como llegaste aqui.\n\n"
            "Frente a ti hay una puerta con el numero 304.\n\n"
            "[red]Escuchas tres golpes al otro lado.[/red]",
            title="HABITACION 304",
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



def encuentro_annie():
    console.clear()

    annie = r"""
                .-----------.
               / /////////// \
              | ///////////// |
              | ///////////// |
               \ /////////// /
                | ||||||||| |
               /| ||||||||| |\
              / |           | \
                |           |
                |           |
                / \         / \
               /   \       /   \
    """

    console.print(
        Panel(
            annie,
            title="AL FINAL DEL PASILLO",
            border_style="red"
        )
    )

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

    input("\nPresiona ENTER para regresar al menu...")

def main():
    while True:
        opcion = mostrar_menu()

        if opcion == "1":
            iniciar_partida()

        elif opcion == "2":
            mostrar_instrucciones()

        elif opcion == "3":
            console.print(
                "\n[red]Hasta pronto...[/red]"
            )
            break


if __name__ == "__main__":
    main()
