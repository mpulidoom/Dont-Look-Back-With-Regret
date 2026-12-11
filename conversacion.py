
import unicodedata

from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt

from memoria import registrar_evento
from capitulos import registrar_capitulo_actual
console = Console()


def normalizar(texto):
    """Quita tildes y convierte el texto a minusculas."""

    texto = texto.lower().strip()

    texto = "".join(
        letra for letra in unicodedata.normalize("NFD", texto)
        if unicodedata.category(letra) != "Mn"
    )

    return texto


def responder_annie(pregunta, historial):
    """Selecciona una respuesta segun la pregunta."""

    pregunta = normalizar(pregunta)

    if any(p in pregunta for p in [
        "quien", "eres", "nombre"
    ]):
        return (
            "La mujer levanta lentamente la cabeza.\n\n"
            "Su cabello sigue ocultando su rostro.\n\n"
            "Sobre la mesa aparece una palabra:\n\n"
            "[italic]ANNIE.[/italic]\n\n"
            "El nombre te resulta familiar, "
            "pero no consigues asociarlo "
            "con un rostro."
        )

    elif any(p in pregunta for p in [
        "amabas", "amaste", "amor", "querias", "querias"
    ]):
        if "ADMITIO_SU_MIEDO" in historial:
            return (
                "La mujer apoya una mano sobre la mesa.\n\n"
                "Un recuerdo te atraviesa:\n"
                "alguien esperaba que fueras sincero.\n\n"
                "Una frase aparece en el cristal:\n\n"
                "[italic]No necesitaba que fueras perfecto.[/italic]"
            )

        return (
            "Ella permanece inmovil.\n\n"
            "Recuerdas muchas oportunidades "
            "de demostrar afecto.\n\n"
            "No recuerdas que hizo ella "
            "despues de cada silencio."
        )

    elif any(p in pregunta for p in [
        "paso", "ocurrio", "perdi", "culpa"
    ]):
        return (
            "La habitacion parece oscurecerse.\n\n"
            "Ves una puerta cerrandose "
            "y recuerdas tu propia frialdad.\n\n"
            "Pero no sabes si aquella "
            "fue realmente la ultima vez."
        )

    elif any(p in pregunta for p in [
        "fuiste", "marchaste", "dejaste", "donde"
    ]):
        return (
            "La silla frente a ti esta vacia "
            "durante un segundo.\n\n"
            "Luego vuelve a estar ocupada.\n\n"
            "En la pared aparece una frase:\n\n"
            "[italic]No todas las despedidas "
            "tienen una ultima palabra.[/italic]"
        )

    elif any(p in pregunta for p in [
        "volver", "verte", "regresar", "quedate"
    ]):
        return (
            "Annie extiende una mano.\n\n"
            "Por un momento deseas alcanzarla.\n\n"
            "Sin embargo, la distancia "
            "entre ambos parece aumentar.\n\n"
            "[red]No sabes si esta pidiendo "
            "que te acerques o que la dejes ir.[/red]"
        )

    elif any(p in pregunta for p in [
        "carta", "escribi", "rompi"
    ]):
        if "DESTRUYO_CARTA_PROPIA" in historial:
            return (
                "Fragmentos de papel aparecen "
                "sobre la mesa.\n\n"
                "Reconoces tu letra.\n\n"
                "No recuerdas haberla visto "
                "recoger los pedazos."
            )

        elif "CONSERVO_CARTA_PROPIA" in historial:
            return (
                "La carta que conservaste "
                "parece pesar en tu bolsillo.\n\n"
                "Annie observa tu mano.\n\n"
                "No sabes si espera que se la entregues."
            )

        return (
            "La mujer observa la mesa vacia.\n\n"
            "Tienes la sensacion de haber dejado "
            "algo importante sin decir."
        )

    else:
        return (
            "La mujer no responde.\n\n"
            "Durante un instante tienes "
            "la sensacion de que intenta "
            "decirte algo.\n\n"
            "Pero no consigues comprenderla."
        )


def conversar_con_annie(historial):
    """Ultima conversacion antes de la decision final."""

    registrar_evento(historial, "ENCONTRO_ANNIE_FINAL")
    
    registrar_capitulo_actual(
        "conversacion",
        historial
    )


    console.clear()

    console.print(
        Panel(
            "La mujer permanece sentada frente a ti.\n\n"
            "Su rostro sigue oculto.\n\n"
            "No sabes cuanto tiempo "
            "podras permanecer aqui.",
            title="03:59 - ANNIE",
            border_style="red"
        )
    )

    input("\nPresiona ENTER para acercarte...")

    preguntas_realizadas = 0

    while preguntas_realizadas < 4:
        console.print(
            f"\n[dim]Preguntas restantes: "
            f"{4 - preguntas_realizadas}[/dim]"
        )

        pregunta = Prompt.ask(
            "\nQue deseas preguntarle?"
        )

        if not pregunta.strip():
            console.print(
                "[yellow]No consigues formular la pregunta.[/yellow]"
            )
            continue

        respuesta = responder_annie(pregunta, historial)

        console.print(
            Panel(
                respuesta,
                title="LO QUE PERCIBES",
                border_style="bright_black"
            )
        )

        preguntas_realizadas += 1

    registrar_evento(
        historial, "TERMINO_CONVERSACION_ANNIE"
    )

    console.print(
        Panel(
            "El reloj marca las 04:00.\n\n"
            "Annie se levanta lentamente.\n\n"
            "Por primera vez comprendes "
            "que hacer mas preguntas "
            "no garantiza encontrar respuestas.\n\n"
            "Hay algo que todavia debes decidir.",
            title="LA ULTIMA PREGUNTA",
            border_style="red"
        )
    )

    input("\nPresiona ENTER para continuar...")
