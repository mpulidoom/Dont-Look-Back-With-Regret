
from laberinto import acertijo_carta_perdida

HISTORIALES = {
    "1": ["CONSERVO_CARTA_PROPIA"],
    "2": ["DESTRUYO_CARTA_PROPIA"],
    "3": []
}

print("\nPRUEBAS DEL ACERTIJO DE LA CARTA")
print("[1] Carta conservada")
print("[2] Carta destruida")
print("[3] Carta no encontrada")

opcion = input("\nSelecciona la ruta: ").strip()

if opcion in HISTORIALES:
    historial = HISTORIALES[opcion].copy()

    resultado = acertijo_carta_perdida(historial)

    print("\nAcertijo resuelto:", resultado)
    print("Historial:", historial)
else:
    print("Opcion no valida")
