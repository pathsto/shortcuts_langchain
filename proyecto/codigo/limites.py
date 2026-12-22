"""Límites y costos del agente, con un modelo guionado que se queda en un bucle.

Requiere:  pip install -r requirements.txt     Corre así:  python limites.py

1. ModelCallLimitMiddleware corta el bucle después de N llamadas al modelo.
2. UsageMetadataCallbackHandler suma los tokens que informa cada respuesta.
   Los tokens de este ejemplo son INVENTADOS (los pone el guion) y el precio es
   FICTICIO: sirven para practicar la cuenta, no para presupuestar.
"""

import sin_trazas  # noqa: F401  (primero: apaga LangSmith heredado del entorno)
from langchain.agents.middleware import ModelCallLimitMiddleware, ToolCallLimitMiddleware
from langchain.messages import HumanMessage
from langchain_core.callbacks import UsageMetadataCallbackHandler

from con_langchain import a_mensajes, armar_agente, ModeloGuionado
from guiones import BUCLE, PEDIDO_CLIENTE
from tienda import Tienda

PRECIO_FICTICIO = {"entrada": 3.00, "salida": 15.00}  # dólares por millón de tokens, inventado


def contar(salida, tienda):
    mensajes = salida.value["messages"]
    del_modelo = sum(1 for m in mensajes if m.type == "ai" and m.tool_calls)
    return del_modelo, len(tienda.registro), mensajes[-1].text


def bucle_con_limite(run_limit):
    """Solo un tope de llamadas al modelo."""
    tienda = Tienda()
    agente = armar_agente(BUCLE, tienda, middleware=[
        ModelCallLimitMiddleware(run_limit=run_limit, exit_behavior="end")])
    salida = agente.invoke({"messages": [HumanMessage(PEDIDO_CLIENTE)]},
                           config={"configurable": {"thread_id": "bucle"}}, version="v2")
    return contar(salida, tienda)


def bucle_con_dos_limites(tope_herramienta, tope_modelo):
    """Un tope por herramienta con exit_behavior="continue" (el valor por defecto)
    bloquea la llamada y avisa al modelo con un error, pero el modelo puede seguir
    pidiendo. Si el modelo no hace caso, el que corta es el tope de llamadas al modelo."""
    tienda = Tienda()
    agente = armar_agente(BUCLE, tienda, middleware=[
        ToolCallLimitMiddleware(tool_name="consultar_pedido", run_limit=tope_herramienta),
        ModelCallLimitMiddleware(run_limit=tope_modelo, exit_behavior="end")])
    salida = agente.invoke({"messages": [HumanMessage(PEDIDO_CLIENTE)]},
                           config={"configurable": {"thread_id": "bucle-h"}}, version="v2")
    return contar(salida, tienda)


def tokens_simulados():
    """Cada vuelta reenvía todo el historial: la entrada crece aunque la salida no."""
    mensajes = a_mensajes(BUCLE[:3])
    for vuelta, m in enumerate(mensajes, start=1):
        entrada = 400 + 150 * (vuelta - 1)  # inventado: sistema + historial que crece
        m.usage_metadata = {"input_tokens": entrada, "output_tokens": 30, "total_tokens": entrada + 30}
        m.response_metadata = {"model_name": "modelo-guionado"}  # el callback agrupa por modelo
    modelo = ModeloGuionado(messages=iter(mensajes))
    uso = UsageMetadataCallbackHandler()
    for _ in mensajes:
        modelo.invoke("hola", config={"callbacks": [uso]})
    total = uso.usage_metadata["modelo-guionado"]
    costo = (total["input_tokens"] * PRECIO_FICTICIO["entrada"]
             + total["output_tokens"] * PRECIO_FICTICIO["salida"]) / 1_000_000
    return total, costo


if __name__ == "__main__":
    pedidos, consultas, ultimo = bucle_con_limite(run_limit=3)
    print(f"Tope de 3 llamadas al modelo: {pedidos} pedidos de herramienta, {consultas} consultas llegaron a la tienda")
    print("   último mensaje:", repr(ultimo[:110]))
    pedidos, consultas, ultimo = bucle_con_dos_limites(tope_herramienta=2, tope_modelo=5)
    print(f"Tope de 2 consultas y 5 llamadas al modelo: {pedidos} pedidos de herramienta, {consultas} llegaron a la tienda")
    print("   último mensaje:", repr(ultimo[:110]))
    total, costo = tokens_simulados()
    print("Tokens (inventados) de 3 vueltas:", {k: total[k] for k in ("input_tokens", "output_tokens", "total_tokens")})
    print(f"   costo con precio ficticio: US$ {costo:.5f}")
