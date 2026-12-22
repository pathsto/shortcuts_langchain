"""Qué pasa cuando una herramienta falla, en LangChain 1.7.1 sin middleware de errores.

Requiere:  pip install -r requirements.txt     Corre así:  python errores_herramienta.py

1. Argumentos inválidos (el modelo manda `id` en vez de `pedido_id`): la validación
   falla y el modelo recibe un ToolMessage con status="error" para corregirse.
2. Excepción adentro de la herramienta (la tienda no responde): la ejecución se corta
   con la excepción. Para convertirla en mensaje hace falta middleware (wrap_tool_call).
"""

import sin_trazas  # noqa: F401  (primero: apaga LangSmith heredado del entorno)
from langchain.agents import create_agent
from langchain.messages import AIMessage, HumanMessage, ToolCall
from langchain.tools import tool

from con_langchain import ModeloGuionado


@tool
def consultar_pedido(pedido_id: str) -> dict:
    """Devuelve el estado de un pedido por su id, por ejemplo A-1002."""
    raise ConnectionError("la tienda no responde")


def probar(args):
    modelo = ModeloGuionado(messages=iter([
        AIMessage("", tool_calls=[ToolCall(name="consultar_pedido", args=args, id="c1")]),
        AIMessage("No pude consultar el pedido."),
    ]))
    agente = create_agent(modelo, tools=[consultar_pedido])
    try:
        salida = agente.invoke({"messages": [HumanMessage("¿Dónde está A-1002?")]})
    except Exception as e:  # noqa: BLE001 — queremos mostrar qué sale
        return f"excepción {type(e).__name__}: {e}"
    herramienta = [m for m in salida["messages"] if m.type == "tool"][0]
    return f"ToolMessage status={herramienta.status}: {herramienta.text.splitlines()[0]} ..."


if __name__ == "__main__":
    print("1. Argumentos inválidos ->", probar({"id": "A-1002"}))
    print("2. Falla adentro       ->", probar({"pedido_id": "A-1002"}))
