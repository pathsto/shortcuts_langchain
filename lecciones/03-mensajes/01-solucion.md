# Variante

1. La lista queda así:
   - `human`: el pedido de Lucía.
   - `ai`: texto vacío; pide `cancelar_pedido` con el id `llamada_1`.
   - `tool`: el rechazo que escribe `HumanInTheLoopMiddleware`, con `status="error"` y `tool_call_id="llamada_1"`.
   - `ai`: «No cancelé el pedido A-1002: hace falta tu confirmación.»
2. Uno `human`, dos `ai` y uno `tool`.
3. Cuatro: sistema, el pedido de Lucía, el `ai` con el pedido y el `tool` con el rechazo.

La herramienta nunca corrió, pero el pedido igual necesita su mensaje de herramienta: sin él, el modelo no sabría qué pasó. En `sin_framework.py` ese mensaje lo escribe el bucle con `{"rechazado": true, ...}`. En las dos versiones, `tienda.intentos_de_cancelar()` devuelve `[]`.

# Transferencia

| Pieza | Tipo | Por qué |
|---|---|---|
| a | `SystemMessage` | Son instrucciones para el asistente |
| b | `HumanMessage` | Lo escribe Sofía |
| c | `AIMessage` | Un solo mensaje del modelo puede traer texto y pedidos a la vez |
| d | `ToolMessage` | Es el resultado de `buscar_prestamo` |
| e | `ToolMessage` | El error no cambia el papel: igual responde a un pedido |
| f | `AIMessage` | Es la respuesta final del modelo |

La regla es la misma que en la tienda: el tipo dice quién habla, no si la operación salió bien. Por eso c es un mensaje y no dos, y e sigue siendo de herramienta.
