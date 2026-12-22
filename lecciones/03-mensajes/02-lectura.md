El modelo puede pedir varias herramientas en una misma vuelta. Lo que une cada resultado con su pedido es un identificador, no el orden en que llegan.

# Caso: emparejar pedidos y resultados

Cada pedido dentro de `tool_calls` trae un `id`. El `ToolMessage` que lo responde lleva ese mismo valor en `tool_call_id`. En el caso 1, `llamada_2` es el pedido de cancelar, y el resultado de la tienda vuelve con `tool_call_id="llamada_2"`.

El proyecto usa esa regla para saber qué acciones ocurrieron de verdad. La función `emparejar` de `veracidad.py` solo usa la biblioteca estándar. Desde `proyecto/codigo/`:

```python
from veracidad import emparejar

eventos = [
    ("llamadas", [("llamada_1", "consultar_pedido", "A-1002")]),
    ("resultado", "llamada_1", {"estado": "preparando"}),
    ("llamadas", [("llamada_2", "cancelar_pedido", "A-1002")]),
    ("resultado", "llamada_2", {"ok": True, "motivo": "cancelado ahora"}),
]
print(emparejar(eventos))
```

Devuelve dos acciones, en el orden en que llegaron los resultados: `("consultar_pedido", "A-1002", {...})` y `("cancelar_pedido", "A-1002", {...})`. Las reglas que aplica son estas:

- Dentro de un turno, cada id es único.
- Un resultado consume su llamada pendiente y no se reutiliza.
- Un id se puede repetir en otro turno solo si su llamada anterior ya tuvo resultado.
- Un resultado sin llamada pendiente corta con `LlamadasAmbiguas` en vez de adivinar.
- Una llamada sin resultado, como una pausa abierta, no cuenta como acción.

## Cuando la respuesta es «no»

Si Lucía no confirma, la herramienta no corre, pero el pedido igual recibe respuesta. `HumanInTheLoopMiddleware` escribe un `ToolMessage` con `status="error"` y este texto: «User rejected the tool call for `cancelar_pedido` with reason: La persona no confirmó la cancelación.» Con eso, el modelo sabe que no se canceló y puede decirlo.

## Para llevarte

Toda llamada pedida necesita un ToolMessage con su mismo id, aunque no se haya ejecutado. Cerrá también las que rechazás.
