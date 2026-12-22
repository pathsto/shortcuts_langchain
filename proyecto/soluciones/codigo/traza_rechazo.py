"""Solución de la unidad 7: la traza local de un rechazo."""

import _ruta  # noqa: F401
from langchain.messages import HumanMessage
from langgraph.types import Command

from con_langchain import armar_agente
from guiones import CONSULTA_Y_NO_CONFIRMA, PEDIDO_CLIENTE
from tienda import Tienda
from traza_local import TrazaLocal

traza, tienda = TrazaLocal(), Tienda()
agente = armar_agente(CONSULTA_Y_NO_CONFIRMA, tienda)
config = {"configurable": {"thread_id": "rechazo"}, "callbacks": [traza]}
pausa = agente.invoke({"messages": [HumanMessage(PEDIDO_CLIENTE)]}, config=config, version="v2")
assert len(pausa.interrupts) == 1  # una decisión por pausa
agente.invoke(Command(resume={pausa.interrupts[0].id: {"type": "reject", "message": "No confirmó."}}),
              config=config, version="v2")
traza.imprimir()
herramientas = [r["nombre"] for r in traza.runs.values() if r["tipo"] == "herramienta"]
print("runs de herramienta:", herramientas)
