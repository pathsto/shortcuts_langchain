"""Solución de la unidad 6: el grafo de la cancelación con un nodo final «avisar».

Corre así (con LangChain instalado):  python grafo_con_aviso.py
"""

import _ruta  # noqa: F401
from typing import Literal, Optional, TypedDict

from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import END, START, StateGraph
from langgraph.types import Command, interrupt

from tienda import Tienda


class Estado(TypedDict):
    pedido_id: str
    pedido: Optional[dict]
    resultado: Optional[dict]
    mensaje: Optional[str]


def armar(tienda):
    def consultar(e: Estado):
        return {"pedido": tienda.consultar(e["pedido_id"])}

    def ruta(e: Estado) -> Literal["confirmar", "avisar"]:
        return "confirmar" if e["pedido"].get("estado") == "preparando" else "avisar"

    def confirmar(e: Estado) -> Command[Literal["cancelar", "avisar"]]:
        respuesta = interrupt(f"¿Confirmás cancelar el pedido {e['pedido_id']}?")
        if not isinstance(respuesta, bool):  # "no" es verdadero en Python: solo True o False
            raise ValueError(f"la respuesta tiene que ser True o False, no {respuesta!r}")
        if respuesta:
            return Command(goto="cancelar")
        return Command(goto="avisar", update={"resultado": {"ok": False, "motivo": "no confirmado"}})

    def cancelar(e: Estado):
        return {"resultado": tienda.cancelar(e["pedido_id"])}

    def avisar(e: Estado):
        # Sin efectos: solo arma el texto a partir de lo que pasó de verdad.
        r, p = e.get("resultado"), e["pedido"]
        if r is None:
            texto = f"Tu pedido {e['pedido_id']} está {p.get('estado', 'sin datos')}; no se puede cancelar."
        elif r["ok"]:
            texto = f"Tu pedido {e['pedido_id']} quedó cancelado."
        else:
            texto = f"No cancelé el pedido {e['pedido_id']}: {r['motivo']}."
        return {"mensaje": texto}

    g = StateGraph(Estado)
    for nombre, f in [("consultar", consultar), ("confirmar", confirmar), ("cancelar", cancelar), ("avisar", avisar)]:
        g.add_node(nombre, f)
    g.add_edge(START, "consultar")
    g.add_conditional_edges("consultar", ruta)
    g.add_edge("cancelar", "avisar")
    g.add_edge("avisar", END)
    return g.compile(checkpointer=InMemorySaver())


if __name__ == "__main__":
    for pedido_id, respuesta, cambio in [("A-1002", True, None), ("A-1002", False, None),
                                         ("A-1001", True, None), ("A-1002", True, "enviado")]:
        tienda = Tienda()
        grafo = armar(tienda)
        config = {"configurable": {"thread_id": "t"}}
        salida = grafo.invoke({"pedido_id": pedido_id, "pedido": None, "resultado": None, "mensaje": None},
                              config=config, version="v2")
        if salida.interrupts:
            if cambio:
                tienda.pedidos[pedido_id]["estado"] = cambio
            salida = grafo.invoke(Command(resume=respuesta), config=config, version="v2")
        print(f"{pedido_id} {respuesta} cambio={cambio}: {salida.value['mensaje']}")
