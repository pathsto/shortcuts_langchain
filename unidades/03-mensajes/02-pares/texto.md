El modelo puede pedir varias herramientas en una misma vuelta. ¿Cómo sabe qué resultado corresponde a cada pedido?

## El identificador

Cada pedido dentro de `tool_calls` trae un `id`. El `ToolMessage` con el resultado lleva ese mismo valor en `tool_call_id`. En el caso, `llamada_2` es el pedido de cancelar, y el resultado de la tienda vuelve con `tool_call_id="llamada_2"`.

==Toda llamada pedida necesita un ToolMessage con su mismo id, aunque no se haya ejecutado.==

## Cuando la respuesta es «no» {ejemplo}

Si Lucía no confirma, la herramienta no corre. Igual, `HumanInTheLoopMiddleware` escribe un `ToolMessage` con `status="error"` y este texto: «User rejected the tool call for `cancelar_pedido` with reason: La persona no confirmó la cancelación». Con eso, el modelo sabe que no se canceló y puede decirlo.

## Para llevarte {llevarte}

Un pedido sin respuesta deja al modelo adivinando. Cerrá cada llamada, también las que rechazás.
