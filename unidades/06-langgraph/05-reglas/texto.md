La regla de LangGraph que más sorprende: al retomar, el nodo no sigue desde la línea del `interrupt()`. Vuelve a correr desde el principio.

## Lo que implica

Todo lo que esté antes del `interrupt()` se ejecuta dos veces: una al pausar y otra al retomar. La documentación pide que los efectos anteriores sean idempotentes o, mejor, que vayan después del `interrupt()` o en otro nodo. También pide no envolver `interrupt()` en `try/except` y no cambiar el orden de varias interrupciones dentro de un nodo.

==Al retomar, el nodo vuelve a correr desde el principio: lo que tenga efectos va después del interrupt() o en otro nodo.==

## La prueba {ejemplo}

`efecto_antes_de_interrupt.py`, en las soluciones, arma un nodo que cancela y después pregunta. Resultado: antes de contestar, el pedido ya está cancelado. Con respuesta «no», hay dos intentos de cancelar.

## Para llevarte {llevarte}

Primero preguntá, después actuá, y si podés, actuá en otro nodo.
