`consultar_pedido` puede correr mil veces sin cambiar nada. `cancelar_pedido` cambia el mundo una vez. Tratalas distinto.

## Tres cuidados para la que cambia

1. **Confirmación**: va en `interrupt_on`, como viste en la unidad 1.
2. **Validación al actuar**: `Tienda.cancelar` vuelve a leer el estado justo antes de cancelar. La documentación de LangGraph pide lo mismo: después de una pausa larga, volver a leer precio, stock o reglas antes del efecto.
3. **Alcance chico**: la herramienta solo cancela. Una herramienta del tipo «modificar cualquier campo del pedido» le daría al modelo más poder del que necesita.

==La herramienta que cambia algo valida el estado en el momento de actuar, no cuando se consultó.==

## En el proyecto {ejemplo}

`con_langgraph.py` cambia el pedido a «enviado» durante la pausa. Lucía dice «sí» y el resultado es `ok: False, motivo: ya está enviado`.

## Para llevarte {llevarte}

Separá las herramientas que leen de las que cambian, y dale a cada una el menor poder posible.
