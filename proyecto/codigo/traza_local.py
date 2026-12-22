"""Una traza del agente de LangChain, capturada en esta máquina, sin cuenta.

Requiere:  pip install -r requirements.txt     Corre así:  python traza_local.py

LangSmith guarda cada paso como un «run» dentro de una «traza». Acá hacemos una
versión casera con un callback de LangChain: registra el comienzo y el fin de cada
paso con su run_id y el de su padre, y no manda nada a ningún servidor.
"""

import sin_trazas  # noqa: F401  (primero: apaga LangSmith heredado del entorno)
import time

from langchain_core.callbacks import BaseCallbackHandler
from langchain.messages import HumanMessage
from langgraph.types import Command

from con_langchain import armar_agente
from guiones import CONSULTA_Y_CANCELA, PEDIDO_CLIENTE
from tienda import Tienda


class TrazaLocal(BaseCallbackHandler):
    def __init__(self):
        self.runs = {}    # run_id -> datos del paso
        self.orden = []   # run_id en orden de llegada

    def _abrir(self, run_id, parent_run_id, tipo, nombre, entrada):
        self.runs[run_id] = {"tipo": tipo, "nombre": nombre, "padre": parent_run_id,
                             "entrada": entrada, "salida": None, "t0": time.perf_counter()}
        self.orden.append(run_id)

    def _cerrar(self, run_id, salida):
        if run_id in self.runs:
            r = self.runs[run_id]
            r["salida"], r["ms"] = salida, round((time.perf_counter() - r["t0"]) * 1000, 1)

    def on_chain_start(self, serialized, inputs, *, run_id, parent_run_id=None, **kw):
        self._abrir(run_id, parent_run_id, "cadena", kw.get("name") or "?", None)

    def on_chain_end(self, outputs, *, run_id, **kw):
        self._cerrar(run_id, None)

    def on_chat_model_start(self, serialized, messages, *, run_id, parent_run_id=None, **kw):
        self._abrir(run_id, parent_run_id, "modelo", kw.get("name") or "modelo",
                    f"{len(messages[0])} mensajes")

    def on_llm_end(self, response, *, run_id, **kw):
        msg = response.generations[0][0].message
        pedido = [c["name"] for c in msg.tool_calls] or msg.text
        self._cerrar(run_id, pedido)

    def on_tool_start(self, serialized, input_str, *, run_id, parent_run_id=None, **kw):
        self._abrir(run_id, parent_run_id, "herramienta", kw.get("name") or serialized.get("name"), input_str)

    def on_tool_end(self, output, *, run_id, **kw):
        self._cerrar(run_id, getattr(output, "content", output))

    def imprimir(self, solo=("modelo", "herramienta")):
        for rid in self.orden:
            r = self.runs[rid]
            if r["tipo"] in solo:
                print(f"   {r['tipo']:<11} {r['nombre']:<18} entrada={r['entrada']!s:<28.28} salida={r['salida']!s:.70}")


if __name__ == "__main__":
    traza, tienda = TrazaLocal(), Tienda()
    agente = armar_agente(CONSULTA_Y_CANCELA, tienda)
    config = {"configurable": {"thread_id": "hilo-traza"}, "callbacks": [traza]}
    pausa = agente.invoke({"messages": [HumanMessage(PEDIDO_CLIENTE)]}, config=config, version="v2")
    print("Primera invocación (termina en la pausa):")
    traza.imprimir()
    n = len(traza.orden)
    assert len(pausa.interrupts) == 1  # una decisión por pausa
    agente.invoke(Command(resume={pausa.interrupts[0].id: {"type": "approve"}}),
                  config=config, version="v2")
    print("Segunda invocación (después de confirmar):")
    traza.orden = traza.orden[n:]
    traza.imprimir()
    raices = sum(1 for r in traza.runs.values() if r["padre"] is None)
    print("   trazas raíz registradas:", raices, "| pasos en total:", len(traza.runs))
