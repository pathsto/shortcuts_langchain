"""Guiones del modelo de mentira: qué «decide» el modelo en cada turno.

Un modelo real elegiría estas respuestas a partir de los mensajes. Acá están
escritas de antemano para que el ejemplo sea gratis, repetible y sin cuenta.
Las mismas respuestas alimentan la versión sin framework y la de LangChain.

Cada respuesta es un dict: {"texto": str, "llamadas": [{"id", "nombre", "args"}]}.
"""

PEDIDO_CLIENTE = "Hola, ¿dónde está mi pedido A-1002? Si todavía no salió, cancelalo."

# El modelo consulta, propone cancelar y, con la respuesta de la herramienta, contesta.
CONSULTA_Y_CANCELA = [
    {"texto": "", "llamadas": [{"id": "llamada_1", "nombre": "consultar_pedido", "args": {"pedido_id": "A-1002"}}]},
    {"texto": "", "llamadas": [{"id": "llamada_2", "nombre": "cancelar_pedido", "args": {"pedido_id": "A-1002"}}]},
    {"texto": "Tu pedido A-1002 (Termo 1 L) seguía en preparación y quedó cancelado.", "llamadas": []},
]

# Mismo arranque, pero la persona no confirma: el modelo tiene que decir que no canceló.
CONSULTA_Y_NO_CONFIRMA = CONSULTA_Y_CANCELA[:2] + [
    {"texto": "Entendido, no cancelé nada. Tu pedido A-1002 sigue en preparación.", "llamadas": []},
]

# Un modelo «apurado» que intenta cancelar sin consultar ni preguntar.
CANCELA_DE_UNA = [
    {"texto": "", "llamadas": [{"id": "llamada_1", "nombre": "cancelar_pedido", "args": {"pedido_id": "A-1002"}}]},
    {"texto": "No cancelé el pedido A-1002: hace falta tu confirmación.", "llamadas": []},
]

# Un modelo que se queda en un bucle consultando una y otra vez (bloque de límites).
BUCLE = [
    {"texto": "", "llamadas": [{"id": f"llamada_{i}", "nombre": "consultar_pedido", "args": {"pedido_id": "A-1002"}}]}
    for i in range(1, 50)
]

# Un modelo que insiste: después de la primera pausa vuelve a pedir la misma cancelación.
# Cada pedido es una pausa distinta y necesita su propia decisión: una aprobación no se reutiliza.
INSISTE = CONSULTA_Y_CANCELA[:2] + [
    {"texto": "", "llamadas": [{"id": "llamada_3", "nombre": "cancelar_pedido", "args": {"pedido_id": "A-1002"}}]},
    {"texto": "Revisé tu pedido A-1002 y te dejo el estado actualizado.", "llamadas": []},
]
