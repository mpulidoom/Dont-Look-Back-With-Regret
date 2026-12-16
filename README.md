
# DON'T LOOK BACK WITH REGRET

### A psychological horror game about memory, guilt and regret.

**DON'T LOOK BACK WITH REGRET** es un videojuego narrativo de terror psicológico desarrollado en Python.

El jugador despierta a las 03:04 en una habitación desconocida. No recuerda cómo llegó allí, pero siente que ha olvidado algo importante.

A medida que explora habitaciones, pasillos y recuerdos fragmentados, empieza a reconocer un nombre: **Annie**.

Algunas memorias se contradicen. Los espacios cambian. Los objetos desaparecen. Y, aunque el protagonista recuerda lo que siente por Annie, es incapaz de recordar su rostro o su voz.

El jugador deberá explorar, resolver acertijos y tomar decisiones para descubrir qué significa continuar viviendo con el arrepentimiento.

## Características

- Historia interactiva de terror psicológico.
- Exploración de habitaciones y escenarios.
- Decisiones que modifican el desarrollo narrativo.
- Sistema de inventario y objetos.
- Acertijos y laberinto con recursividad.
- Registro de decisiones y recuerdos.
- Sistema de guardado y continuación de partida.
- Eventos narrativos y apariciones inesperadas.
- Arte visual representado en la terminal mediante Chafa.
- Conversación con Annie mediante reconocimiento aproximado de preguntas con RapidFuzz.
- Dos finales posibles.

## Tecnologías

- Python 3
- Rich: interfaz de texto, menús y paneles.
- RapidFuzz: reconocimiento aproximado de preguntas.
- Chafa: representación de imágenes en la terminal.
- JSON: almacenamiento de partidas.

## Instalación

### 1. Clonar el repositorio

```bash
git clone https://github.com/mpulidoom/Dont-Look-Back-With-Regret.git
cd Dont-Look-Back-With-Regret
```

### 2. Instalar las dependencias de Python

```bash
python -m pip install -r requirements.txt
```

También es necesario instalar **Chafa** por separado y asegurarse de que el comando `chafa` esté disponible desde la terminal.

### 3. Ejecutar el videojuego

```bash
python main.py
```

En Windows, según la configuración de Python, también se puede ejecutar mediante:

```powershell
py main.py
```

## Cómo jugar

El jugador interactúa con el videojuego desde la terminal.

- Selecciona opciones utilizando los números del menú.
- Presiona ENTER cuando se solicite continuar.
- Explora los escenarios e inspecciona los objetos.
- Lee las pistas antes de resolver los acertijos.
- Toma decisiones: algunas tendrán consecuencias posteriores.
- Durante el encuentro final con Annie, escribe preguntas completas.

El juego permite guardar el progreso y continuar una partida anterior.

## Estructura del proyecto

| Archivo | Función |
|---|---|
| `main.py` | Menú principal e inicio del videojuego. |
| `pasillo.py` | Exploración del pasillo y transición entre escenas. |
| `habitacion303.py` | Exploración de la habitación 303. |
| `laberinto.py` | Laberinto y acertijos. |
| `recuerdo.py` | Escena de los recuerdos. |
| `incendio.py` | Escena del incendio. |
| `ausencia.py` | Escena narrativa sobre la ausencia. |
| `palabras.py` | Escena narrativa sobre las palabras no dichas. |
| `archivo_annie.py` | Archivo de recuerdos de Annie. |
| `conversacion.py` | Conversación final con Annie. |
| `comprension_annie.py` | Reconocimiento de preguntas mediante RapidFuzz. |
| `finales.py` | Desenlaces del videojuego. |
| `memoria.py` | Registro de acontecimientos y decisiones. |
| `guardado.py` | Guardado y carga de partidas. |
| `capitulos.py` | Control del progreso por capítulos. |
| `arte_visual.py` | Visualización de imágenes en la terminal. |
| `imagenes/` | Recursos visuales del juego. |

## Conceptos de programación aplicados

Este proyecto utiliza:

1. Funciones para organizar las mecánicas.
2. Condicionales para determinar eventos y consecuencias.
3. Ciclos para mantener la interacción del jugador.
4. Listas para registrar decisiones y acontecimientos.
5. Recursividad en el funcionamiento del laberinto.
6. Archivos JSON para almacenar y recuperar el progreso.
7. Modularización mediante diferentes archivos Python.
8. Bibliotecas externas para la interfaz, imágenes y reconocimiento aproximado de texto.

## Sobre el proyecto

Videojuego desarrollado como proyecto académico para la asignatura **Programación de Computadores**.

Su propuesta combina programación, narrativa interactiva y terror psicológico.

---

*Some memories refuse to disappear. Others refuse to return.*
