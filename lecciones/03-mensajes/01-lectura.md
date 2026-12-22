El modelo no recibe un texto suelto: recibe una lista ordenada de mensajes, cada uno con su papel, y la relee entera en cada vuelta.

# Caso: la conversación de Lucía, mensaje por mensaje

LangChain tiene una clase por papel. También acepta diccionarios con `role` y `content`, que es lo que usa `sin_framework.py`.

| Clase | `role` | Quién lo escribe |
|---|---|---|
| `SystemMessage` | `system` | Vos: las instrucciones (`system_prompt`) |
| `HumanMessage` | `user` | La persona, acá Lucía |
| `AIMessage` | `assistant` | El modelo: texto, pedidos de herramienta o las dos cosas |
| `ToolMessage` | `tool` | El bucle, con el resultado de una herramienta |

Así queda el estado al terminar el caso 1 de `con_langchain.py` (la salida está en `proyecto/evidencia/salida-con_langchain.txt`):

| Nº | Tipo | Contenido |
|---|---|---|
| 1 | `human` | «Hola, ¿dónde está mi pedido A-1002? Si todavía no salió, cancelalo.» |
| 2 | `ai` | Texto vacío; pide `consultar_pedido` |
| 3 | `tool` | Estado `preparando`, producto Termo 1 L |
| 4 | `ai` | Texto vacío; pide `cancelar_pedido` |
| 5 | `tool` | `ok: true`, motivo «cancelado ahora» |
| 6 | `ai` | «Tu pedido A-1002 (Termo 1 L) seguía en preparación y quedó cancelado.» |

El mensaje de sistema no está en esa lista: `create_agent` lo pone primero en cada llamada al modelo. Por eso la traza local cuenta 2 mensajes en la primera llamada, el de sistema y el de Lucía.

## Cómo leer la lista

- Cada `ai` con pedidos va seguido por un `tool` por cada pedido.
- Un `ai` con texto vacío no es un error: lo que dice está en `tool_calls`.
- El último `ai` es lo único que el modelo le dice a Lucía, y aun así el proyecto arma la respuesta con los hechos de la tienda.

Para verlo sin instalar nada, corré `python3 sin_framework.py` desde `proyecto/codigo/`. El bloque `mensajes` muestra la misma secuencia con `user`, `assistant` y `tool`.

## Para llevarte

Si querés saber por qué el modelo hizo algo, leé en orden la lista de mensajes que recibió.
