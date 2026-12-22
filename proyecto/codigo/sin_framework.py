"""El agente de la tienda sin ningún framework: solo Python estándar.

Corre así, sin instalar nada:  python3 sin_framework.py

El «modelo» es un doble guionado (ver guiones.py). La puerta de confirmación,
en cambio, es código de verdad: el modelo puede pedir cancelar, pero el bucle no
ejecuta esa herramienta sin una decisión humana.
"""

import json

from guiones import CONSULTA_Y_CANCELA, CONSULTA_Y_NO_CONFIRMA, PEDIDO_CLIENTE
from tienda import Tienda
from veracidad import emparejar, ids_unicos, respuesta_segun_hechos

# Lo que el modelo puede pedir. La descripción es lo que un modelo real leería.
HERRAMIENTAS = {
    "consultar_pedido": "Devuelve el estado de un pedido por su id, por ejemplo A-1002.",
    "cancelar_pedido": "Cancela un pedido que sigue en preparación.",
}
REQUIEREN_CONFIRMACION = {"cancelar_pedido"}


class ModeloGuionado:
    """Doble del modelo: devuelve la próxima respuesta del guion en cada llamada."""

    def __init__(self, guion):
        self.respuestas = iter(guion)
        self.llamadas = 0

    def responder(self, mensajes, herramientas):
        # Un modelo real leería `mensajes` y `herramientas` para decidir.
        self.llamadas += 1
        return next(self.respuestas)


def ejecutar(llamada, tienda):
    """Traduce una llamada pedida por el modelo a una función de la tienda."""
    nombre, args = llamada["nombre"], llamada["args"]
    if nombre == "consultar_pedido":
        return tienda.consultar(args["pedido_id"])
    if nombre == "cancelar_pedido":
        return tienda.cancelar(args["pedido_id"])
    return {"error": f"herramienta desconocida: {nombre}"}


class FaltaConfirmacion(Exception):
    """Hay una pausa sin una decisión explícita: no se retoma ni se cancela nada."""


def validar_decision(aprobar):
    """Solo True o False deciden. Un texto como "no" es verdadero en Python y no se acepta."""
    if not isinstance(aprobar, bool):
        raise ValueError(f"la decisión tiene que ser True o False, no {aprobar!r}")


def nuevo_estado(texto_cliente):
    return {"mensajes": [{"role": "user", "content": texto_cliente}],
            "pendiente": None, "cola": [], "llamadas_modelo": 0, "fin": None,
            "respuesta": None, "traza": []}


def agregar_resultado(estado, llamada, resultado):
    estado["traza"].append(["herramienta", llamada["nombre"], llamada["args"], resultado])
    estado["mensajes"].append({"role": "tool", "tool_call_id": llamada["id"],
                               "content": json.dumps(resultado, ensure_ascii=False)})


def procesar_llamadas(estado, llamadas, tienda):
    """Ejecuta las llamadas en orden. Devuelve True si quedó en pausa antes de alguna."""
    for i, llamada in enumerate(llamadas):
        if llamada["nombre"] in REQUIEREN_CONFIRMACION:
            # Pausa: el bucle devuelve el control sin ejecutar nada.
            estado["pendiente"] = llamada
            estado["cola"] = llamadas[i + 1:]  # lo que el modelo pidió después, sin tocar
            estado["traza"].append(["pausa", llamada["nombre"], llamada["args"]])
            return True
        agregar_resultado(estado, llamada, ejecutar(llamada, tienda))
    return False


def acciones(mensajes):
    """Cada herramienta pedida, emparejada con su resultado: cada resultado consume su llamada."""
    eventos = []
    for m in mensajes:
        if m["role"] == "assistant" and m.get("tool_calls"):
            eventos.append(("llamadas", [(c["id"], c["nombre"], c["args"]["pedido_id"]) for c in m["tool_calls"]]))
        elif m["role"] == "tool":
            eventos.append(("resultado", m["tool_call_id"], json.loads(m["content"])))
    return emparejar(eventos)


def anotar_respuesta(estado, tienda):
    """Arma la respuesta para la persona con las acciones y la tienda; el mensaje del modelo queda intacto."""
    texto = respuesta_segun_hechos(acciones(estado["mensajes"]), tienda)
    estado["respuesta"] = texto
    estado["traza"].append(["respuesta", texto])


def correr(estado, modelo, tienda, aprobar=None, max_llamadas_modelo=6):
    """Avanza el bucle hasta una respuesta final, una pausa o el límite.

    Si hay una cancelación esperando, `aprobar` (True o False) la resuelve primero.
    Sin decisión (None) el estado sigue en pausa y no se ejecuta nada. Cada llamada
    a correr resuelve como mucho una pausa: una aprobación no sirve para la siguiente.
    El estado es un dict que se puede guardar como JSON y retomar después.
    """
    if estado["pendiente"] is not None:
        if aprobar is None:
            return estado
        validar_decision(aprobar)
        llamada, cola = estado["pendiente"], estado["cola"]
        estado["pendiente"], estado["cola"] = None, []
        estado["traza"].append(["decision", aprobar])
        if aprobar:
            resultado = ejecutar(llamada, tienda)
        else:
            resultado = {"rechazado": True, "motivo": "La persona no confirmó la cancelación."}
        agregar_resultado(estado, llamada, resultado)
        if procesar_llamadas(estado, cola, tienda):
            return estado

    while True:
        if estado["llamadas_modelo"] >= max_llamadas_modelo:
            estado["fin"] = "limite"
            estado["traza"].append(["limite", max_llamadas_modelo])
            return estado

        respuesta = modelo.responder(estado["mensajes"], HERRAMIENTAS)
        # Ids repetidos en un turno: no se ejecuta nada de ese turno.
        ids_unicos([c["id"] for c in respuesta["llamadas"]])
        estado["llamadas_modelo"] += 1
        estado["traza"].append(["modelo", respuesta["texto"] or None,
                                [c["nombre"] for c in respuesta["llamadas"]]])
        estado["mensajes"].append({"role": "assistant", "content": respuesta["texto"],
                                   "tool_calls": respuesta["llamadas"]})

        if not respuesta["llamadas"]:
            estado["fin"] = "respuesta"
            anotar_respuesta(estado, tienda)
            return estado

        if procesar_llamadas(estado, respuesta["llamadas"], tienda):
            return estado


def conversacion(guion, decisiones, pedido=PEDIDO_CLIENTE):
    """Una conversación completa, con una decisión explícita por cada pausa, en orden.

    `decisiones` es una lista de True/False. Si aparece una pausa sin decisión, se
    corta con FaltaConfirmacion y la cancelación pausada no se ejecuta. Cada pausa
    se guarda como JSON, como si la respuesta llegara horas después.
    """
    if isinstance(decisiones, bool) or not isinstance(decisiones, (list, tuple)):
        raise ValueError("decisiones tiene que ser una lista de True/False, una por pausa")
    for d in decisiones:
        validar_decision(d)
    pendientes = list(decisiones)
    tienda, modelo = Tienda(), ModeloGuionado(guion)
    guardado = {}  # hace de base de datos: hilo -> estado en JSON

    estado = correr(nuevo_estado(pedido), modelo, tienda)
    while estado["pendiente"]:
        guardado["hilo-1"] = json.dumps(estado, ensure_ascii=False)  # la pausa puede durar horas
        estado = json.loads(guardado["hilo-1"])  # otra petición retoma el mismo hilo
        if not pendientes:
            raise FaltaConfirmacion(f"falta la decisión para {estado['pendiente']['nombre']} "
                                    f"{estado['pendiente']['args']}")
        estado = correr(estado, modelo, tienda, aprobar=pendientes.pop(0))
    if pendientes:
        raise ValueError(f"sobran {len(pendientes)} decisiones")
    return estado, tienda, modelo


def imprimir(estado, tienda, modelo):
    print("   traza:")
    for paso in estado["traza"]:
        print("    ", json.dumps(paso, ensure_ascii=False))
    print("   mensajes:")
    for m in estado["mensajes"]:
        pide = [(c["nombre"], c["args"]) for c in m.get("tool_calls", [])]
        print(f"     {m['role']:>9}: {m['content']!r}" + (f" pide {pide}" if pide else ""))
    print("   respuesta a la persona:", repr(estado["respuesta"]))
    print("   llamadas al modelo:", modelo.llamadas, "| intentos de cancelar:", tienda.intentos_de_cancelar())


if __name__ == "__main__":
    print("Caso 1 · la persona confirma")
    imprimir(*conversacion(CONSULTA_Y_CANCELA, [True]))
    print("Caso 2 · la persona no confirma")
    imprimir(*conversacion(CONSULTA_Y_NO_CONFIRMA, [False]))
