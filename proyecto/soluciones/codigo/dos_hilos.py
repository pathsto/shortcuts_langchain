"""Solución de la unidad 5: dos clientes a la vez con el mismo agente.

El doble guionado no sabe de hilos: entrega la próxima respuesta a quien le pregunte.
Por eso el guion se escribe en el orden en que se van a pedir las respuestas:
Lucía 1 y 2, Tomás 1 y 2, y al retomar, Tomás 3 y Lucía 3.
"""

import _ruta  # noqa: F401
from langchain.messages import HumanMessage
from langgraph.types import Command

from con_langchain import armar_agente
from tienda import Tienda


def r(texto="", **llamada):
    llamadas = [{"id": llamada["id"], "nombre": llamada["nombre"], "args": {"pedido_id": llamada["pedido"]}}] if llamada else []
    return {"texto": texto, "llamadas": llamadas}


GUION = [
    r(id="l1", nombre="consultar_pedido", pedido="A-1002"),
    r(id="l2", nombre="cancelar_pedido", pedido="A-1002"),
    r(id="t1", nombre="consultar_pedido", pedido="A-1004"),
    r(id="t2", nombre="cancelar_pedido", pedido="A-1004"),
    r("Entendido, Tomás: no cancelé el pedido A-1004."),
    r("Lucía, tu pedido A-1002 quedó cancelado."),
]

tienda = Tienda()
tienda.pedidos["A-1004"] = {"cliente": "Tomás", "estado": "preparando", "producto": "Yerba 1 kg"}
agente = armar_agente(GUION, tienda)
lucia = {"configurable": {"thread_id": "lucia"}}
tomas = {"configurable": {"thread_id": "tomas"}}

pausa_l = agente.invoke({"messages": [HumanMessage("Cancelá A-1002")]}, config=lucia, version="v2")
pausa_t = agente.invoke({"messages": [HumanMessage("Cancelá A-1004")]}, config=tomas, version="v2")
print("pausas:", [i.value["args"] for i in pausa_l.interrupts], [i.value["args"] for i in pausa_t.interrupts])

assert len(pausa_l.interrupts) == 1 and len(pausa_t.interrupts) == 1  # una decisión por pausa
(pausa_lucia,), (pausa_tomas,) = pausa_l.interrupts, pausa_t.interrupts

# Se retoma en orden inverso: primero Tomás dice que no, después Lucía dice que sí.
fin_t = agente.invoke(Command(resume={pausa_tomas.id: {"type": "reject", "message": "Tomás no confirmó."}}), config=tomas, version="v2")
fin_l = agente.invoke(Command(resume={pausa_lucia.id: {"type": "approve"}}), config=lucia, version="v2")
print("Tomás:", fin_t.value["messages"][-1].text)
print("Lucía:", fin_l.value["messages"][-1].text)
print("estados:", {p: tienda.pedidos[p]["estado"] for p in ("A-1002", "A-1004")})
print("mensajes por hilo:", len(fin_l.value["messages"]), len(fin_t.value["messages"]))
