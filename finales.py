
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt

from memoria import registrar_evento
from capitulos import registrar_capitulo_actual
console = Console()


def mostrar_final(historial):
    """Presenta la decision final del protagonista."""

    registrar_capitulo_actual(
        "finales",
        historial
    )

    console.clear()


    console.print(
        Panel(
            "Annie permanece frente a ti.\n\n"
            "No puedes recordar su rostro.\n"
            "Tampoco puedes recuperar su voz.\n\n"
            "Pero ahora sabes cuanto significo para ti.\n\n"
            "El reloj marca las 04:00.",
            title="LA ULTIMA DECISION",
            border_style="red"
        )
    )

    console.print("\n[1] Negarte a dejarla marchar")
    console.print("[2] Decir lo que nunca dijiste y despedirte")

    decision = Prompt.ask(
        "\nQue decides hacer?",
        choices=["1", "2"]
    )

    if decision == "1":
        final_arrepentimiento(historial)

    else:
        final_aceptacion(historial)


def final_arrepentimiento(historial):
    """Final I: atrapado en el arrepentimiento."""

    registrar_evento(
        historial, "FINAL_ARREPENTIMIENTO"
    )

    from guardado import cargar_partida, guardar_partida

    datos = cargar_partida() or {}
    datos["capitulo"] = "finales"
    datos["partida_terminada"] = True
    datos["final_obtenido"] = "arrepentimiento"

    guardar_partida(datos)

    console.clear()

    console.print(
        Panel(
            "Intentas alcanzar a Annie.\n\n"
            "Le suplicas que no desaparezca.\n\n"
            "La distancia entre ambos aumenta.\n\n"
            "Corres hacia ella.\n\n"
            "El pasillo se alarga con cada paso.\n\n"
            "[red]No puedes alcanzarla.[/red]",
            title="NO TE VAYAS",
            border_style="red"
        )
    )

    input("\nPresiona ENTER para continuar...")

    console.clear()

    console.print(
        Panel(
            "Abres los ojos.\n\n"
            "Estas acostado sobre un suelo frio.\n\n"
            "Frente a ti hay una puerta.\n\n"
            "En ella puedes leer:\n\n"
            "[bold red]304[/bold red]\n\n"
            "El reloj marca las 03:04.\n\n"
            "Escuchas tres golpes.\n\n"
            "[italic]Esta vez tampoco "
            "consigues recordar su rostro.[/italic]",
            title="EL CICLO",
            border_style="red"
        )
    )

    console.print(
        "\n[bold red]FINAL I - EL ARREPENTIMIENTO[/bold red]"
    )

    input("\nPresiona ENTER para regresar al menu...")


def final_aceptacion(historial):
    """Final II: aceptar la perdida sin olvidar el amor."""

    registrar_evento(
        historial, "FINAL_ACEPTACION"
    )

    from guardado import cargar_partida, guardar_partida

    datos = cargar_partida() or {}
    datos["capitulo"] = "finales"
    datos["partida_terminada"] = True
    datos["final_obtenido"] = "aceptacion"

    guardar_partida(datos)

    console.clear()

    if "DESTRUYO_CARTA_PROPIA" in historial:
        detalle = (
            "Recuerdas la carta que destruiste.\n"
            "Ya no puedes reconstruir sus palabras.\n\n"
        )

    elif "CONSERVO_CARTA_PROPIA" in historial:
        detalle = (
            "Sacas la carta que conservaste.\n"
            "La sostienes por ultima vez.\n\n"
        )

    else:
        detalle = (
            "Piensas en todas las palabras "
            "que nunca llegaste a escribir.\n\n"
        )

    console.print(
        Panel(
            detalle
            + "Miras hacia donde esta Annie.\n\n"
            "No consigues distinguir su rostro.\n\n"
            "Pero esta vez no le pides que se quede.\n\n"
            "[italic]Te ame.\n"
            "No supe demostrarlo.\n"
            "Y siento no habertelo dicho.[/italic]\n\n"
            "La figura permanece inmovil.\n\n"
            "Cuando vuelves a mirar, "
            "la silla esta vacia.",
            title="LO QUE NUNCA DIJISTE",
            border_style="cyan"
        )
    )

    input("\nPresiona ENTER para continuar...")

    console.clear()

    console.print(
        Panel(
            "La puerta del edificio esta abierta.\n\n"
            "Por primera vez, entra luz del exterior.\n\n"
            "Das un paso.\n\n"
            "No has olvidado lo que sentiste.\n"
            "Tampoco has recuperado "
            "todo lo que perdiste.\n\n"
            "Pero comprendes que puedes "
            "seguir viviendo.\n\n"
            "[italic]No vuelves a mirar atras.[/italic]",
            title="UN NUEVO AMANECER",
            border_style="green"
        )
    )

    console.print(
        "\n[bold cyan]FINAL II - APRENDER A DEJAR IR[/bold cyan]"
    )

    input("\nPresiona ENTER para regresar al menu...")
