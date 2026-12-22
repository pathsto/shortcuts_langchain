Ahora vas a correr la versión con LangChain y a comparar sus mensajes con los de la versión sin framework. La instalación es gratis y no pide cuenta. Si no podés instalar, la salida está en `proyecto/evidencia/`.

# Caso: el rechazo en las dos versiones

Desde `proyecto/codigo/`, con Python 3.11 o más nuevo:

```sh
python3 sin_framework.py
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
python con_langchain.py
```

`requirements.txt` fija las versiones 1.7.1 de `langchain`, 1.9.6 de `langchain-core` y 1.3.5 de `langgraph`. Este es el caso 2, en el que Lucía no confirma, puesto lado a lado:

| `sin_framework.py` | `con_langchain.py` | Contenido |
|---|---|---|
| `user` | `human` | El pedido de Lucía |
| `assistant` | `ai` | Pide `consultar_pedido` |
| `tool` | `tool` | A-1002 en preparación |
| `assistant` | `ai` | Pide `cancelar_pedido` |
| `tool` | `tool` | El rechazo |
| `assistant` | `ai` | «Entendido, no cancelé nada. Tu pedido A-1002 sigue en preparación.» |

## Quién escribe el rechazo

- Sin framework, lo escribe el bucle: `{"rechazado": true, "motivo": "La persona no confirmó la cancelación."}`.
- Con LangChain, lo escribe `HumanInTheLoopMiddleware`: «User rejected the tool call for `cancelar_pedido` with reason: La persona no confirmó la cancelación.», con `status="error"`.

Cada versión tiene una función `acciones` que empareja cada llamada con su resultado:

- La de `sin_framework.py` convierte el JSON de cada resultado. Si hubo rechazo, la clave `rechazado` ya viene ahí, porque la escribió el bucle.
- La de `con_langchain.py` mira `status`. Si vale `"error"`, escribe `{"rechazado": True}`; si no, convierte el JSON.

Quien lee la clave `rechazado` es `veracidad.py`, para las dos versiones, al armar la respuesta a la persona.

## Pasos sin mensaje

La `traza` de `sin_framework.py` tiene pasos que no son mensajes: `pausa`, `decision` y `respuesta`. Ocurren en el bucle, no en la conversación, y el modelo no los ve.

## Para llevarte

Las dos versiones producen la misma conversación. Cambia quién escribe cada pieza.
