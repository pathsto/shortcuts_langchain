"""Solución de la unidad 2: un guion para A-1001, que ya salió. Solo biblioteca estándar.

Corre así:  python3 guion_a1001.py
"""

import _ruta  # noqa: F401
from sin_framework import conversacion, imprimir

GUION_A1001 = [
    {"texto": "", "llamadas": [{"id": "llamada_1", "nombre": "consultar_pedido", "args": {"pedido_id": "A-1001"}}]},
    {"texto": "Tu pedido A-1001 ya salió, así que no se puede cancelar.", "llamadas": []},
]

if __name__ == "__main__":
    estado, tienda, modelo = conversacion(GUION_A1001, [], pedido="¿Dónde está mi pedido A-1001?")  # sin pausas: sin decisiones
    imprimir(estado, tienda, modelo)
    print("   hubo pausa:", any(paso[0] == "pausa" for paso in estado["traza"]))
