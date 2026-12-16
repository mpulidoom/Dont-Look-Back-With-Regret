
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from arte_visual import mostrar_imagen
from memoria import registrar_evento
from capitulos import registrar_capitulo_actual

console = Console()

RECUERDOS = [
    "Habia alguien esperando una respuesta.",
    "Recuerdas una conversacion que terminaste demasiado pronto.",
    "Alguien intento acercarse. Tu retrocediste.",
    "Hay una puerta al final. Esta vez no desaparece."
]


def acertijo_del_silencio(historial):
    """Acertijo sobre el recuerdo que el protagonista evita."""

    console.print(
        Panel(
            "Tres frases aparecen sobre la puerta:\n\n"
            "Ella esperaba que hablaras.\n"
            "Tu sabias lo que sentias.\n"
            "La respuesta nunca llego.\n\n"
            "[red]¿Que ocurrio realmente?[/red]",
            title="LA PUERTA QUE RECUERDA",
            border_style="red"
        )
    )

    console.print("\n[1] Annie nunca quiso escucharme.")
    console.print("[2] Tenia miedo de expresar lo que sentia.")
    console.print("[3] Nunca senti nada por ella.")

    respuesta = Prompt.ask(
        "\nElige tu respuesta",
        choices=["1", "2", "3"]
    )

    if respuesta == "2":
        registrar_evento(
            historial, "RESOLVIO_ACERTIJO_SILENCIO"
        )

        console.print(
            Panel(
                "La cerradura comienza a girar.\n\n"
                "Recuerdas todas las veces que "
                "quisiste decir algo.\n\n"
                "[italic]Y todas las veces "
                "que elegiste callar.[/italic]\n\n"
                "[green]La puerta se abre.[/green]",
                title="UN RECUERDO ACEPTADO",
                border_style="green"
            )
        )

        input("\nPresiona ENTER para continuar...")
        return True

    console.print(
        Panel(
            "La puerta permanece cerrada.\n\n"
            "Al otro lado escuchas tres golpes.\n\n"
            "Una figura aparece detras de ti.\n"
            "Su rostro esta completamente oculto.\n\n"
            "[red]Cuando te das la vuelta, "
            "ya no esta.[/red]",
            title="EL LABERINTO TE RECHAZA",
            border_style="red"
        )
    )

    input("\nPresiona ENTER para intentarlo nuevamente...")
    return False


def acertijo_del_espejo(historial):
    """Acertijo basado en los registros contradictorios."""

    console.print(
        Panel(
            "EXPEDIENTE 303\n\n"
            "[green]TU RECUERDO:[/green]\n"
            "Viste una mujer detras de ti.\n"
            "Al darte la vuelta, no habia nadie.\n\n"
            "[red]REGISTRO DEL EDIFICIO:[/red]\n"
            "El objeto que permitio verla fue "
            "retirado hace diecisiete anos.\n\n"
            "¿Que objeto no deberia existir?",
            title="EL OBJETO IMPOSIBLE",
            border_style="red"
        )
    )

    respuesta = Prompt.ask(
        "\nEscribe el nombre del objeto"
    ).lower().strip()

    if respuesta in ["espejo", "el espejo"]:
        registrar_evento(
            historial, "RESOLVIO_ACERTIJO_ESPEJO"
        )

        console.print(
            Panel(
                "La pared comienza a agrietarse.\n\n"
                "Detras de ella aparece un espejo.\n\n"
                "Tu reflejo permanece inmovil.\n"
                "Tu sigues respirando.\n\n"
                "Entonces, lentamente, "
                "el reflejo comienza a sonreir.\n\n"
                "[red]Tu no estas sonriendo.[/red]\n\n"
                "El cristal se rompe.\n"
                "El camino queda abierto.",
                title="EL REFLEJO",
                border_style="red"
            )
        )

        input("\nPresiona ENTER para continuar...")
        return True

    console.print(
        Panel(
            "RESPUESTA INCORRECTA.\n\n"
            "Una voz parece surgir "
            "desde el interior de las paredes.\n\n"
            "[italic]No todo lo que viste "
            "sigue existiendo.[/italic]\n\n"
            "[red]La puerta permanece cerrada.[/red]",
            title="RECUERDO RECHAZADO",
            border_style="red"
        )
    )

    input("\nPresiona ENTER para intentarlo de nuevo...")
    return False



def acertijo_carta_perdida(historial):
    """Acertijo que cambia segun las decisiones del jugador."""

    console.print(
        Panel(
            "Una puerta sin cerradura bloquea el corredor.\n\n"
            "Sobre la madera aparece una frase:\n\n"
            "[italic]No todas las palabras desaparecen "
            "cuando destruyes el papel.[/italic]",
            title="LA CARTA QUE NUNCA LLEGO",
            border_style="red"
        )
    )

    # CAMINO 1: EL JUGADOR CONSERVO LA CARTA
    if "CONSERVO_CARTA_PROPIA" in historial:

        console.print(
            Panel(
                "Sacas la carta de tu bolsillo.\n\n"
                "Reconoces tu propia letra:\n\n"
                "[italic]Quise decirte tantas cosas, "
                "pero siempre guarde silencio.[/italic]\n\n"
                "Una palabra aparece debajo:\n"
                "[red]¿Que fue lo que siempre guardaste?[/red]",
                title="LA CARTA CONSERVADA",
                border_style="yellow"
            )
        )

        respuesta = Prompt.ask(
            "\nEscribe la palabra"
        ).lower().strip()

        correcto = respuesta in ["silencio", "el silencio"]

    # CAMINO 2: EL JUGADOR DESTRUYO LA CARTA
    elif "DESTRUYO_CARTA_PROPIA" in historial:

        console.print(
            Panel(
                "Fragmentos de papel caen del techo.\n\n"
                "Reconoces tres partes de una frase:\n\n"
                "A. Pero siempre...\n"
                "B. Quise decirte tantas cosas...\n"
                "C. Guarde silencio.\n\n"
                "¿En que orden estaban escritas?",
                title="LOS FRAGMENTOS",
                border_style="red"
            )
        )

        console.print("\n[1] A - B - C")
        console.print("[2] B - A - C")
        console.print("[3] C - B - A")

        respuesta = Prompt.ask(
            "\nElige el orden correcto",
            choices=["1", "2", "3"]
        )

        correcto = respuesta == "2"

    # CAMINO 3: EL JUGADOR NUNCA ENCONTRO LA CARTA
    else:

        console.print(
            Panel(
                "No llevas ninguna carta.\n\n"
                "Sin embargo, una frase aparece "
                "lentamente sobre la pared:\n\n"
                "Ella esperaba una respuesta.\n"
                "Tu conocias las palabras.\n"
                "Pero elegiste no pronunciarlas.\n\n"
                "[red]¿Que quedo entre ustedes?[/red]",
                title="EL MENSAJE AUSENTE",
                border_style="red"
            )
        )

        console.print("\n[1] Una promesa")
        console.print("[2] El silencio")
        console.print("[3] Una mentira")

        respuesta = Prompt.ask(
            "\nElige tu respuesta",
            choices=["1", "2", "3"]
        )

        correcto = respuesta == "2"

    # RESULTADO DEL ACERTIJO
    if correcto:

        registrar_evento(
            historial, "RESOLVIO_ACERTIJO_CARTA"
        )

        console.print(
            Panel(
                "La puerta comienza a abrirse.\n\n"
                "Detras no hay ninguna habitacion.\n"
                "Solo una hoja completamente blanca.\n\n"
                "Por un instante aparece una frase:\n\n"
                "[italic]Todavia puedes recordar "
                "lo que nunca dijiste.[/italic]\n\n"
                "[green]El camino queda libre.[/green]",
                title="RECUERDO RECUPERADO",
                border_style="green"
            )
        )

        input("\nPresiona ENTER para continuar...")
        return True

    console.print(
        Panel(
            "La puerta permanece cerrada.\n\n"
            "Escuchas el sonido de papel rasgandose.\n\n"
            "Cuando miras hacia atras, "
            "hay una figura inmovil.\n\n"
            "[red]No consigues verle el rostro.[/red]\n\n"
            "Parpadeas. Ya no esta.",
            title="RECUERDO INCOMPLETO",
            border_style="red"
        )
    )

    input("\nPresiona ENTER para volver a intentarlo...")
    return False

def recorrer_laberinto(historial, nivel=0):
    """
    Funcion recursiva para explorar el laberinto.

    Cada llamada representa un nivel.
    True significa que el jugador encontro la salida.
    False significa que retrocedio.
    """

    while True:
        console.clear()

        console.print(
            Panel(
                f"PROFUNDIDAD: {nivel}\n\n"
                f"{RECUERDOS[nivel]}",
                title="LABERINTO DE RECUERDOS",
                border_style="red"
            )
        )

        if nivel == 3:
            console.print(
                "\n[red]Una puerta aparece frente a ti.[/red]"
            )

            console.print("[1] Abrir la puerta")
            console.print("[2] Retroceder")

            opcion = Prompt.ask(
                "\nQue deseas hacer?",
                choices=["1", "2"]
            )

            if opcion == "1":
                registrar_evento(
                    historial, "SUPERO_LABERINTO"
                )

                console.print(
                    Panel(
                        "La puerta se abre.\n\n"
                        "Detras no hay otra habitacion.\n\n"
                        "Solo una fotografia rota.\n\n"
                        "[red]Reconoces tu propia silueta, "
                        "pero no recuerdas quien "
                        "estaba a tu lado.[/red]",
                        title="EL ULTIMO RECUERDO",
                        border_style="red"
                    )
                )

                input("\nPresiona ENTER para continuar...")
                return True

            return False

        console.print("\n[1] Avanzar por el pasillo")
        console.print("[2] Retroceder")

        opcion = Prompt.ask(
            "\nQue deseas hacer?",
            choices=["1", "2"]
        )

        if opcion == "1":

            if nivel == 0:
                if "RESOLVIO_ACERTIJO_CARTA" not in historial:
                    if not acertijo_carta_perdida(historial):
                        continue
            if nivel == 1:
                if "RESOLVIO_ACERTIJO_ESPEJO" not in historial:
                    if not acertijo_del_espejo(historial):
                        continue

        
            if nivel == 2:
                if "RESOLVIO_ACERTIJO_SILENCIO" not in historial:
                    if not acertijo_del_silencio(historial):
                        continue

            llego_al_final = recorrer_laberinto(
                historial, nivel + 1
            )

            if llego_al_final:
                return True

        else:
            return False


def explorar_laberinto(historial):
    """Punto de entrada al laberinto."""

    registrar_evento(
        historial, "ENTRO_LABERINTO"
    )

    registrar_capitulo_actual(
        "laberinto",
        historial
    )

    console.clear()

    console.print(
        "\n[bold red]EL LABERINTO DE LOS RECUERDOS[/bold red]\n"
    )

    mostrar_imagen("laberinto", ancho=90, alto=35)

    console.print(
        "\n[dim]Las puertas se repiten a ambos lados.[/dim]"
    )

    console.print(
        "[dim]No recuerdas haber recorrido este lugar.[/dim]"
    )

    input("\nPresiona ENTER para adentrarte...")

    llego_al_final = recorrer_laberinto(historial)

    if llego_al_final:
        console.print(
            "[green]Has encontrado la salida "
            "del laberinto.[/green]"
        )
    else:
        console.print(
            "[yellow]Abandonas el laberinto.[/yellow]"
        )

    input("\nPresiona ENTER para regresar...")
    return llego_al_final
