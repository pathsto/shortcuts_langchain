# Variante

1. Cuatro llamadas: consultar, cancelar, cancelar otra vez y responder.
2. 2, 4, 6 y 8. Cada vuelta suma el pedido del modelo y su resultado. El segundo resultado de cancelar es `ok: True` con «ya estaba cancelado», pero igual es un mensaje.
3. 2 + 4 + 6 + 8 = 20.

La repetición del modelo no cambió la tienda, porque cancelar es idempotente, pero sí encareció la conversación: una vuelta inútil sumó 8 mensajes al total.

# Transferencia

1. Cinco: sistema, pedido de la persona, un `ai` con los dos pedidos y dos `tool`, uno por pedido.
2. No. La regla de 2n supone un pedido por vuelta. La forma general es contar 1 mensaje del modelo más 1 resultado por pedido en cada vuelta: acá la vuelta sumó 3.
3. No. El rechazo también es un `ToolMessage`, así que la llamada siguiente recibe los mismos mensajes que si la herramienta hubiera corrido. Lo que no cambia es la tienda.

Contar por pedidos y no por vueltas es la misma idea que en la cápsula de pares: cada pedido tiene su respuesta, y cada respuesta viaja en todas las llamadas que siguen.
