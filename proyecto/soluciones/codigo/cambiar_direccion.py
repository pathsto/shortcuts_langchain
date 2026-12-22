"""Solución de la unidad 4: una tercera herramienta con efectos, cambiar_direccion.

Corre así (con LangChain instalado):  python cambiar_direccion.py
"""

import _ruta  # noqa: F401
from langchain.agents import create_agent
from langchain.agents.middleware import HumanInTheLoopMiddleware
from langchain.messages import HumanMessage
from langchain.tools import tool
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import Command

from con_langchain import SISTEMA, ModeloGuionado, a_mensajes
from tienda import Tienda


class TiendaConDireccion(Tienda):
    def cambiar_direccion(self, pedido_id: str, direccion: str) -> dict:
        """Como cancelar: vuelve a leer el estado y solo actúa si sigue en preparación."""
        self.registro.append(("cambiar_direccion", pedido_id))
        pedido = self.pedidos.get(pedido_id)
        if pedido is None:
            return {"pedido_id": pedido_id, "ok": False, "motivo": "no existe"}
        if pedido["estado"] != "preparando":
            return {"pedido_id": pedido_id, "ok": False, "motivo": f"ya está {pedido['estado']}"}
        pedido["direccion"] = direccion
        return {"pedido_id": pedido_id, "ok": True, "direccion": direccion}


GUION = [
    {"texto": "", "llamadas": [{"id": "d1", "nombre": "consultar_pedido", "args": {"pedido_id": "A-1002"}}]},
    {"texto": "", "llamadas": [{"id": "d2", "nombre": "cambiar_direccion",
                                "args": {"pedido_id": "A-1002", "direccion": "Av. Siempreviva 742"}}]},
    {"texto": "Listo, cambié la dirección del pedido A-1002.", "llamadas": []},
]


def armar(tienda, guion):
    @tool
    def consultar_pedido(pedido_id: str) -> dict:
        """Devuelve el estado de un pedido por su id, por ejemplo A-1002."""
        return tienda.consultar(pedido_id)

    @tool
    def cambiar_direccion(pedido_id: str, direccion: str) -> dict:
        """Cambia la dirección de entrega de un pedido que sigue en preparación.

        Usala solo después de consultar el pedido y cuando la persona dio la dirección nueva.
        pedido_id: el código, por ejemplo A-1002. direccion: calle, número y localidad.
        Devuelve ok y, si no se pudo, el motivo.
        """
        return tienda.cambiar_direccion(pedido_id, direccion)

    return create_agent(
        model=ModeloGuionado(messages=iter(a_mensajes(guion))),
        tools=[consultar_pedido, cambiar_direccion],
        system_prompt=SISTEMA,
        middleware=[HumanInTheLoopMiddleware(interrupt_on={
            "cambiar_direccion": {"allowed_decisions": ["approve", "edit", "reject"]},
            "consultar_pedido": False,
        }, interrupt_mode="per_call")],
        checkpointer=InMemorySaver(),
    )


if __name__ == "__main__":
    tienda = TiendaConDireccion()
    agente = armar(tienda, GUION)
    config = {"configurable": {"thread_id": "direccion"}}
    pausa = agente.invoke({"messages": [HumanMessage("Cambiá la dirección de A-1002")]}, config=config, version="v2")
    assert "direccion" not in tienda.pedidos["A-1002"], "no debe cambiar antes de confirmar"
    print("pausa:", [i.value["args"] for i in pausa.interrupts])
    assert len(pausa.interrupts) == 1, "una decisión por pausa: acá se espera una sola"
    (interrupcion,) = pausa.interrupts
    # La persona corrige la dirección antes de aprobar (decisión edit).
    corregida = {"type": "edit", "edited_action": {"name": "cambiar_direccion",
                 "args": {"pedido_id": "A-1002", "direccion": "Av. Siempreviva 744"}}}
    final = agente.invoke(Command(resume={interrupcion.id: corregida}), config=config, version="v2")
    assert tienda.pedidos["A-1002"]["direccion"] == "Av. Siempreviva 744", "edit no guardó la dirección corregida"
    print("dirección guardada:", tienda.pedidos["A-1002"]["direccion"])
    print("lo que recibió el modelo:", [m.text[:90] for m in final.value["messages"] if m.type == "tool"][-1])
    print("pedido enviado:", TiendaConDireccion().cambiar_direccion("A-1001", "Otra 1"))
