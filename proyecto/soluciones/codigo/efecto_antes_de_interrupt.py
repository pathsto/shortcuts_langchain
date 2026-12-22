"""Solución de la unidad 6: qué pasa si el efecto va antes de interrupt().

Se arma un nodo «confirmar» mal escrito, que cancela y después pregunta.
Al retomar, LangGraph vuelve a correr el nodo desde el principio.
"""

import _ruta  # noqa: F401
from typing import Optional, TypedDict

from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import END, START, StateGraph
from langgraph.types import Command, interrupt

from tienda import Tienda


class Estado(TypedDict):
    pedido_id: str
    resultado: Optional[dict]


tienda = Tienda()


def confirmar_mal(estado: Estado):
    resultado = tienda.cancelar(estado["pedido_id"])      # efecto ANTES de preguntar
    respuesta = interrupt(f"¿Confirmás cancelar {estado['pedido_id']}?")
    return {"resultado": {**resultado, "respuesta": respuesta}}


g = StateGraph(Estado)
g.add_node("confirmar", confirmar_mal)
g.add_edge(START, "confirmar")
g.add_edge("confirmar", END)
grafo = g.compile(checkpointer=InMemorySaver())
config = {"configurable": {"thread_id": "mal"}}

grafo.invoke({"pedido_id": "A-1002", "resultado": None}, config=config, version="v2")
print("antes de contestar, estado del pedido:", tienda.pedidos["A-1002"]["estado"])
salida = grafo.invoke(Command(resume=False), config=config, version="v2")
print("respuesta: False (no) | intentos de cancelar:", tienda.intentos_de_cancelar())
print("resultado:", salida.value["resultado"])
