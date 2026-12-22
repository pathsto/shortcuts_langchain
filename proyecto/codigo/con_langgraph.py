"""El flujo de cancelación como grafo explícito de LangGraph 1.3.5.

Requiere:  pip install -r requirements.txt     Corre así:  python con_langgraph.py

Acá no hay modelo: el camino es fijo (consultar -> confirmar -> cancelar) y eso
es justamente lo que LangGraph deja escribir cuando no querés que un modelo
decida el orden. La pausa usa interrupt() y se retoma con Command(resume=...).
"""

import sin_trazas  # noqa: F401  (primero: apaga LangSmith heredado del entorno)

from typing import Literal, Optional, TypedDict  # noqa: E402

from langgraph.checkpoint.memory import InMemorySaver  # noqa: E402
from langgraph.graph import END, START, StateGraph  # noqa: E402
from langgraph.types import Command, interrupt  # noqa: E402

from tienda import Tienda  # noqa: E402


class Estado(TypedDict):
    pedido_id: str
    pedido: Optional[dict]
    resultado: Optional[dict]


def armar_grafo(tienda):
    def consultar(estado: Estado):
        return {"pedido": tienda.consultar(estado["pedido_id"])}

    def ruta_tras_consultar(estado: Estado) -> Literal["confirmar", "__end__"]:
        # Paso determinista: si no está en preparación, ni siquiera se pregunta.
        return "confirmar" if estado["pedido"].get("estado") == "preparando" else END

    def confirmar(estado: Estado) -> Command[Literal["cancelar", "__end__"]]:
        # Nada con efectos antes de interrupt(): al retomar, este nodo corre de nuevo.
        respuesta = interrupt({"pregunta": f"¿Confirmás cancelar el pedido {estado['pedido_id']}?",
                               "pedido": estado["pedido"]})
        if not isinstance(respuesta, bool):  # "no" es verdadero en Python: solo True o False
            raise ValueError(f"la respuesta tiene que ser True o False, no {respuesta!r}")
        if respuesta:
            return Command(goto="cancelar")
        return Command(goto=END, update={"resultado": {"ok": False, "motivo": "no confirmado"}})

    def cancelar(estado: Estado):
        # La tienda vuelve a leer el estado: el pedido pudo salir durante la pausa.
        return {"resultado": tienda.cancelar(estado["pedido_id"])}

    g = StateGraph(Estado)
    g.add_node("consultar", consultar)
    g.add_node("confirmar", confirmar)
    g.add_node("cancelar", cancelar)
    g.add_edge(START, "consultar")
    g.add_conditional_edges("consultar", ruta_tras_consultar)
    g.add_edge("cancelar", END)
    return g.compile(checkpointer=InMemorySaver())


def correr(pedido_id, respuesta, cambio_durante_pausa=None):
    """`respuesta` es True (confirma) o False (no confirma); se valida antes de empezar."""
    if not isinstance(respuesta, bool):
        raise ValueError(f"la respuesta tiene que ser True o False, no {respuesta!r}")
    tienda = Tienda()
    grafo = armar_grafo(tienda)
    config = {"configurable": {"thread_id": f"hilo-{pedido_id}"}}
    salida = grafo.invoke({"pedido_id": pedido_id, "pedido": None, "resultado": None},
                          config=config, version="v2")
    preguntas = [i.value["pregunta"] for i in salida.interrupts]
    if preguntas:
        if cambio_durante_pausa:
            tienda.pedidos[pedido_id]["estado"] = cambio_durante_pausa
        salida = grafo.invoke(Command(resume=respuesta), config=config, version="v2")
    return preguntas, salida.value["resultado"], tienda


if __name__ == "__main__":
    for pedido_id, respuesta, cambio in [("A-1002", True, None), ("A-1002", False, None),
                                         ("A-1001", True, None), ("A-1002", True, "enviado")]:
        preguntas, resultado, tienda = correr(pedido_id, respuesta, cambio)
        print(f"{pedido_id} respuesta={respuesta} cambio_en_pausa={cambio}")
        print("   preguntó:", preguntas or "nada")
        print("   resultado:", resultado, "| intentos de cancelar:", tienda.intentos_de_cancelar())
