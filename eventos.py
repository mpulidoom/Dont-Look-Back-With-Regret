
import random

# Eventos normales y eventos vinculados a recuerdos.

EVENTOS_NORMALES = [
    "Escuchas tres golpes. No vienen de la puerta.",
    "La luz parpadea. Durante un instante, hay dos sombras.",
    "Sientes que alguien esta de pie detras de ti."
]

EVENTOS_NOTA = [
    "Una frase aparece en la pared: 'Ya te lo adverti'.",
    "La nota esta doblada de una forma diferente.",
    "Alguien ha escrito tu nombre debajo de la advertencia."
]


def generar_evento(historial, probabilidad=0.30):
    """
    Devuelve un evento de Annie o None.

    probabilidad: valor entre 0 y 1.
    """

    if random.random() >= probabilidad:
        return None

    eventos = EVENTOS_NORMALES.copy()

    if "LEYO_NOTA" in historial:
        eventos.extend(EVENTOS_NOTA)

    return random.choice(eventos)
