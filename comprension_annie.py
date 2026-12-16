
import re
import unicodedata
from rapidfuzz import fuzz, process


TEMAS = {
    "identidad": [
        "quien eres",
        "como te llamas",
        "cual es tu nombre",
        "te conozco",
        "quien soy para ti"
    ],

    "amor": [
        "me amas",
        "me amabas",
        "todavia me quieres",
        "me sigues queriendo",
        "sentias algo por mi",
        "alguna vez me quisiste",
        "fui importante para ti"
    ],

    "perdon": [
        "puedes perdonarme",
        "me perdonarias",
        "me odias",
        "estas enojada conmigo",
        "me guardas rencor",
        "puedes disculparme"
    ],

    "culpa": [
        "fue mi culpa",
        "que hice mal",
        "por que te hice dano",
        "soy culpable",
        "cometi un error"
    ],

    "memoria": [
        "por que no recuerdo tu rostro",
        "por que no recuerdo tu cara",
        "por que te olvide",
        "que recuerdos perdi",
        "por que no puedo recordarte",
        "he perdido la memoria"
    ],

    "incendio": [
        "que paso con el incendio",
        "el fuego fue real",
        "por que habia llamas",
        "que se quemo aquella noche",
        "que ocurrio durante el incendio"
    ],

    "despedida": [
        "por que te fuiste",
        "por que me dejaste",
        "por que desapareciste",
        "donde estuviste",
        "por que te marchaste"
    ],

    "regreso": [
        "volveremos a vernos",
        "podemos estar juntos",
        "puedes quedarte conmigo",
        "volveras algun dia",
        "te volvere a encontrar"
    ],

    "carta": [
        "leiste mi carta",
        "recuerdas mi carta",
        "que paso con la carta",
        "por que nunca te entregue la carta",
        "que decia mi carta"
    ],

    "realidad": [
        "esto es real",
        "estoy sonando",
        "estoy muerto",
        "por que estoy aqui",
        "esto es una pesadilla",
        "por que se repite todo"
    ],

    "pasado": [
        "que paso entre nosotros",
        "que ocurrio aquella noche",
        "como termino nuestra historia",
        "que sucedio en el pasado",
        "que nos paso"
    ],

    "sentimientos": [
        "como te sientes",
        "estas triste",
        "eres feliz",
        "todavia sufres",
        "como estas"
    ]
}


def normalizar_pregunta(texto):
    """Normaliza una pregunta para facilitar su comparacion."""

    texto = texto.lower().strip()

    texto = "".join(
        letra for letra in unicodedata.normalize("NFD", texto)
        if unicodedata.category(letra) != "Mn"
    )

    texto = re.sub(r"[^a-z0-9\s]", " ", texto)

    return " ".join(texto.split())


def interpretar_pregunta(pregunta):
    """
    Identifica el tema mas parecido a la pregunta.

    Devuelve (tema, puntuacion).
    No necesita internet ni modelos pesados.
    """

    texto = normalizar_pregunta(pregunta)

    if not texto:
        return "desconocido", 0.0

    # Preparar ejemplos y sus categorias.
    ejemplos = []
    categorias = []

    for tema, frases in TEMAS.items():
        for frase in frases:
            ejemplos.append(frase)
            categorias.append(tema)

    # Buscar la expresion mas similar.
    resultado = process.extractOne(
        texto,
        ejemplos,
        scorer=fuzz.WRatio
    )

    if resultado is None:
        return "desconocido", 0.0

    _, puntuacion, indice = resultado

    if puntuacion < 65:
        return "desconocido", puntuacion / 100

    return categorias[indice], puntuacion / 100
