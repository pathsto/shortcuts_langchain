"""El mismo agente de la tienda con LangChain 1.7.1.

Requiere instalar (gratis, sin cuenta):  pip install -r requirements.txt
Corre así:  python con_langchain.py

El modelo sigue siendo un doble guionado: GenericFakeChatModel, la clase que la
documentación oficial recomienda para pruebas unitarias. Lo que sí es real es
todo lo demás: create_agent, las herramientas, el middleware de confirmación
(HumanInTheLoopMiddleware) y el checkpointer en memoria (InMemorySaver).
Para usar un modelo de verdad cambiarías una línea (ver MODELO_REAL); eso
necesita una cuenta y una clave de un proveedor, y este curso no lo ejecuta.
"""

import sin_trazas  # noqa: F401  (primero: apaga LangSmith heredado del entorno)

import json  # noqa: E402

from langchain.agents import create_agent  # noqa: E402
from langchain.agents.middleware import HumanInTheLoopMiddleware, after_model  # noqa: E402
from langchain.messages import AIMessage, HumanMessage, ToolCall  # noqa: E402
from langchain.tools import tool  # noqa: E402
from langchain_core.language_models.fake_chat_models import GenericFakeChatModel  # noqa: E402
from langgraph.checkpoint.memory import InMemorySaver  # noqa: E402
from langgraph.types import Command  # noqa: E402

from guiones import CONSULTA_Y_CANCELA, CONSULTA_Y_NO_CONFIRMA, PEDIDO_CLIENTE  # noqa: E402
from tienda import Tienda  # noqa: E402
from veracidad import emparejar, ids_unicos, respuesta_segun_hechos  # noqa: E402

MODELO_REAL = "anthropic:claude-sonnet-5"  # ejemplo de la documentación; no se usa acá

SISTEMA = ("Sos el asistente de una tienda. Consultá el pedido antes de actuar. "
           "Cancelá solo si sigue en preparación.")


class ModeloGuionado(GenericFakeChatModel):
    """GenericFakeChatModel no implementa bind_tools; la guía de pruebas lo resuelve así."""

    def bind_tools(self, tools, **kwargs):
        return self


def a_mensajes(guion):
    """Convierte los guiones compartidos en AIMessage con tool_calls."""
    return [AIMessage(content=r["texto"],
                      tool_calls=[ToolCall(name=c["nombre"], args=c["args"], id=c["id"])
                                  for c in r["llamadas"]])
            for r in guion]


@after_model
def ids_de_llamada_unicos(state, runtime):
    """Corta antes de ejecutar herramientas si el modelo repitió un id en el mismo turno."""
    # Otro middleware (por ejemplo un tope) puede haber dejado último un mensaje sin llamadas.
    ids_unicos([c["id"] for c in getattr(state["messages"][-1], "tool_calls", None) or []])
    return None


def armar_agente(guion, tienda, **extra):
    @tool
    def consultar_pedido(pedido_id: str) -> dict:
        """Devuelve el estado de un pedido por su id, por ejemplo A-1002."""
        return tienda.consultar(pedido_id)

    @tool
    def cancelar_pedido(pedido_id: str) -> dict:
        """Cancela un pedido que sigue en preparación."""
        return tienda.cancelar(pedido_id)

    return create_agent(
        model=ModeloGuionado(messages=iter(a_mensajes(guion))),
        tools=[consultar_pedido, cancelar_pedido],
        system_prompt=SISTEMA,
        middleware=[
            ids_de_llamada_unicos,
            HumanInTheLoopMiddleware(
                interrupt_on={
                    "cancelar_pedido": {"allowed_decisions": ["approve", "reject"]},
                    "consultar_pedido": False,
                },
                interrupt_mode="per_call",
            ),
            *extra.pop("middleware", []),
        ],
        checkpointer=InMemorySaver(),
        **extra,
    )


class FaltaConfirmacion(Exception):
    """Hay una pausa sin una decisión explícita: no se retoma ni se cancela nada."""


def decision_para(aprobar):
    """Traduce una decisión humana a la respuesta del middleware.

    Solo se acepta un booleano: True aprueba y False rechaza. Un texto como "no"
    o "si", None o un número son errores, porque en Python "no" es verdadero.
    """
    if not isinstance(aprobar, bool):
        raise ValueError(f"la decisión tiene que ser True o False, no {aprobar!r}")
    if aprobar:
        return {"type": "approve"}
    return {"type": "reject", "message": "La persona no confirmó la cancelación."}


def acciones(mensajes):
    """Cada herramienta pedida, emparejada con su ToolMessage: cada resultado consume su llamada."""
    eventos = []
    for m in mensajes:
        if m.type == "ai" and m.tool_calls:
            eventos.append(("llamadas", [(c["id"], c["name"], c["args"]["pedido_id"]) for c in m.tool_calls]))
        elif m.type == "tool":
            # status="error": el middleware rechazó y la herramienta nunca corrió.
            resultado = {"rechazado": True} if m.status == "error" else json.loads(m.text)
            eventos.append(("resultado", m.tool_call_id, resultado))
    return emparejar(eventos)


def respuesta_final(final, tienda):
    """El texto para la persona, armado con todas las acciones y el estado de la tienda."""
    return respuesta_segun_hechos(acciones(final.value["messages"]), tienda)


def conversacion(guion, decisiones, hilo="hilo-1", pedido=PEDIDO_CLIENTE):
    """Corre una conversación con una decisión explícita por cada pausa, en orden.

    `decisiones` es una lista de booleanos, una por pausa. Cada decisión se usa una
    sola vez. Si aparece una pausa sin decisión, se corta con FaltaConfirmacion antes
    de retomar, así que la herramienta pausada no se ejecuta.
    """
    if isinstance(decisiones, bool) or not isinstance(decisiones, (list, tuple)):
        raise ValueError("decisiones tiene que ser una lista de True/False, una por pausa")
    for d in decisiones:
        decision_para(d)  # valida todo antes de tocar la tienda
    pendientes = list(decisiones)
    tienda = Tienda()
    agente = armar_agente(guion, tienda)
    config = {"configurable": {"thread_id": hilo}}

    salida = agente.invoke({"messages": [HumanMessage(pedido)]}, config=config, version="v2")
    pausas = []
    while salida.interrupts:
        respuestas = {}
        for interrupcion in salida.interrupts:
            if not pendientes:
                raise FaltaConfirmacion(f"falta la decisión para {interrupcion.value['name']} "
                                        f"{interrupcion.value['args']}")
            respuestas[interrupcion.id] = decision_para(pendientes.pop(0))
            pausas.append(interrupcion)
        salida = agente.invoke(Command(resume=respuestas), config=config, version="v2")
    if pendientes:
        raise ValueError(f"sobran {len(pendientes)} decisiones: hubo {len(pausas)} pausas")
    return pausas, salida, tienda


def imprimir(pausas, final, tienda):
    for i in pausas:
        print("   pausa:", {k: i.value[k] for k in ("name", "args")})
    for m in final.value["messages"]:
        llamadas = [(c["name"], c["args"]) for c in getattr(m, "tool_calls", [])]
        print(f"   {m.type:>6}: {m.text!r}" + (f" pide {llamadas}" if llamadas else ""))
    print("   respuesta a la persona:", repr(respuesta_final(final, tienda)))
    print("   intentos de cancelar:", tienda.intentos_de_cancelar())


if __name__ == "__main__":
    print("Caso 1 · la persona confirma")
    imprimir(*conversacion(CONSULTA_Y_CANCELA, [True]))
    print("Caso 2 · la persona no confirma")
    imprimir(*conversacion(CONSULTA_Y_NO_CONFIRMA, [False]))
