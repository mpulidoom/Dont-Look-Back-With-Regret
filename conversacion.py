
import unicodedata
from comprension_annie import interpretar_pregunta
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from guardado import guardar_partida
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


def es_pregunta_valida(texto):
    """
    Comprueba si el jugador intenta formular
    una pregunta real.

    No exige signos de interrogacion porque
    el jugador puede escribir sin ellos.
    """

    import re

    pregunta = normalizar(texto)

    palabras = re.findall(r"[a-z0-9]+", pregunta)

    if not palabras:
        return False

    # Entradas para saltarse la conversacion.
    entradas_invalidas = {
        "k", "h", "a", "x", "ok", "xd",
        "asdf", "qwerty", "123", "hola",
        "si", "no", "skip", "pasar",
        "siguiente", "continuar"
    }

    if pregunta in entradas_invalidas:
        return False

    # Una sola letra o ruido no constituyen preguntas.
    if len(pregunta) < 4:
        return False

    # Permitir preguntas breves pero naturales.
    preguntas_cortas = {
        "por que", "quien eres", "que paso",
        "me amas", "me odias", "estas bien",
        "donde estas", "eres real"
    }

    if pregunta in preguntas_cortas:
        return True

    # Inicio habitual de una pregunta.
    inicios = {
        "que", "quien", "quienes", "como",
        "cuando", "donde", "por", "porque",
        "cual", "cuales", "cuanto",
        "puedes", "podrias", "sabes",
        "recuerdas", "crees", "quieres",
        "sientes", "eras", "eres",
        "estas", "estabas", "fui",
        "fuiste", "te", "me", "nos",
        "hay", "habia", "deberia",
        "deberiamos", "volverias"
    }

    if len(palabras) >= 2 and palabras[0] in inicios:
        return True

    # Aceptar otras preguntas escritas con ?.
    if "?" in texto and len(palabras) >= 2:
        return True

    return False

def responder_annie_anterior(pregunta, historial):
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

def responder_annie(pregunta, historial):
    """Responde segun el tema y los recuerdos del protagonista."""

    tema, confianza = interpretar_pregunta(pregunta)

    if tema == "identidad":
        return (
            "Annie inclina la cabeza.\n\n"
            "Sobre el cristal aparece su nombre.\n\n"
            "[italic]ANNIE.[/italic]\n\n"
            "Sabes que la conociste profundamente.\n"
            "Pero su rostro permanece fuera de tu memoria."
        )

    elif tema == "amor":
        if "ADMITIO_SU_MIEDO" in historial:
            return (
                "Annie acerca una mano a la tuya.\n\n"
                "[italic]No necesitaba que fueras perfecto.[/italic]\n\n"
                "Recuerdas todas las veces que quisiste "
                "decir algo y elegiste callar."
            )

        return (
            "Las dos tazas aparecen nuevamente.\n\n"
            "Una mano invisible acerca una hacia ti.\n\n"
            "[italic]Habia cosas que nunca necesite "
            "que me prometieras. Solo que me dijeras.[/italic]"
        )

    elif tema == "perdon":
        return (
            "Annie permanece inmovil.\n\n"
            "La palabra PERDON aparece escrita "
            "sobre la mesa.\n\n"
            "Poco despues, desaparece.\n\n"
            "[italic]No puedes pedirle al pasado "
            "que cambie por ti.[/italic]"
        )

    elif tema == "culpa":
        return (
            "Escuchas el sonido de una puerta.\n\n"
            "Recuerdas haber respondido con frialdad "
            "cuando alguien esperaba ternura.\n\n"
            "[italic]Una historia nunca cabe "
            "entera dentro de una culpa.[/italic]"
        )

    elif tema == "memoria":
        return (
            "Annie se acerca.\n\n"
            "Por un instante crees que vas "
            "a distinguir su rostro.\n\n"
            "Pero el recuerdo se deshace.\n\n"
            "[red]Puedes recordar cuanto la extrañas. "
            "No puedes recordar como era.[/red]"
        )

    elif tema == "incendio":
        return (
            "Las paredes parecen arder.\n\n"
            "No sientes calor.\n\n"
            "Annie permanece al otro lado del humo.\n\n"
            "[italic]¿Recuerdas el fuego... "
            "o recuerdas lo que sentiste?[/italic]"
        )

    elif tema == "despedida":
        return (
            "La silla de Annie queda vacia.\n\n"
            "Luego vuelve a estar ocupada.\n\n"
            "[italic]Hay despedidas que ocurren "
            "mucho antes de que alguien se marche.[/italic]"
        )

    elif tema == "regreso":
        return (
            "Annie extiende lentamente una mano.\n\n"
            "Cuando intentas alcanzarla, "
            "la distancia parece aumentar.\n\n"
            "[italic]Volver no siempre significa "
            "encontrarnos de nuevo.[/italic]"
        )

    elif tema == "carta":
        if "DESTRUYO_CARTA_PROPIA" in historial:
            return (
                "Aparecen fragmentos de papel "
                "sobre la mesa.\n\n"
                "[italic]Incluso las palabras destruidas "
                "fueron escritas alguna vez.[/italic]"
            )

        if "CONSERVO_CARTA_PROPIA" in historial:
            return (
                "Sientes el peso de la carta "
                "en tu bolsillo.\n\n"
                "Annie mira hacia tu mano.\n\n"
                "[italic]Todavia la tienes.[/italic]"
            )

        return (
            "Una carta sin destinatario aparece "
            "entre ustedes.\n\n"
            "No recuerdas haberla entregado."
        )

    elif tema == "realidad":
        return (
            "El reloj marca las 03:04.\n\n"
            "Parpadeas. Ahora marca las 03:59.\n\n"
            "[italic]¿Que cambiaria para ti "
            "saber si esto es real?[/italic]"
        )

    elif tema == "pasado":
        return (
            "La habitacion parece cambiar.\n\n"
            "Ves dos personas sentadas frente a frente.\n\n"
            "Una espera una respuesta.\n"
            "La otra permanece en silencio.\n\n"
            "No recuerdas como termino la escena."
        )

    elif tema == "sentimientos":
        return (
            "Annie baja lentamente la cabeza.\n\n"
            "Su cabello oculta cualquier expresion.\n\n"
            "[italic]Hay preguntas que hiciste "
            "demasiado tarde.[/italic]"
        )

    # Pregunta valida, pero fuera de los temas conocidos.
    return (
        "Annie permanece frente a ti.\n\n"
        "Una sombra atraviesa la habitacion.\n\n"
        "[italic]No se si puedo darte "
        "la respuesta que estas buscando.[/italic]\n\n"
        "Por primera vez, el silencio no "
        "parece un castigo, sino una pregunta."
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

        if not es_pregunta_valida(pregunta):
            console.clear()

            console.print(
                Panel(
                    "Annie permanece inmovil.\n\n"
                    "Su cabeza se inclina lentamente.\n\n"
                    "[red]¿Otra vez?[/red]\n\n"
                    "Incluso ahora, cuando puedes "
                    "hablar conmigo, eliges "
                    "no decir nada.\n\n"
                    "Las luces comienzan a apagarse.\n\n"
                    "Escuchas una puerta cerrarse.\n\n"
                    "[bold red]03:04 AM[/bold red]",
                    title="ANNIE HA PERDIDO LA PACIENCIA",
                    border_style="red"
                )
            )

            registrar_evento(
                historial,
                "ANNIE_RECHAZO_CONVERSACION"
            )

            input("\nPresiona ENTER para continuar...")

            return False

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

            # Reiniciar la historia desde la habitacion 304.
            # Conservar solamente el recuerdo del rechazo.
    nueva_partida = {
                "capitulo": "habitacion_304",
                "nota_leida": False,
                "llave_recogida": False,
                "historial": ["ANNIE_RECHAZO_CONVERSACION"],
                "partida_terminada": False,
                "reinicio_annie_pendiente": True
            }

    guardar_partida(nueva_partida)

    return False
