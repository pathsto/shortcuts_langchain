Vas a atender a dos clientes ficticios con el mismo agente: Lucía quiere cancelar A-1002 y Tomás, A-1004. Las consignas completas están en `proyecto/practicas.md`, unidad 5.

# Caso: dos hilos, un fake model que no sabe de hilos

1. Agregá a la tienda el pedido A-1004 de Tomás, en preparación.
2. Invocá el agente con `thread_id="lucia"` y después con `thread_id="tomas"`. Los dos quedan en pausa.
3. Retomá al revés: primero Tomás dice «no» y después Lucía dice «sí».
4. Comprobá que A-1002 quedó cancelado, que A-1004 sigue en preparación y que cada hilo tiene sus propios mensajes.

## La trampa

El checkpointer separa los hilos, pero el fake model tiene una sola lista de respuestas y le entrega la siguiente a quien le pregunte. Por eso el guion se escribe en el orden en que el agente va a pedir respuestas, no por cliente:

| Pedido al fake model | Hilo | Respuesta |
|---|---|---|
| 1 | Lucía | Consultar A-1002 |
| 2 | Lucía | Cancelar A-1002, y queda en pausa |
| 3 | Tomás | Consultar A-1004 |
| 4 | Tomás | Cancelar A-1004, y queda en pausa |
| 5 | Tomás | «Entendido, Tomás: no cancelé el pedido A-1004.» |
| 6 | Lucía | «Lucía, tu pedido A-1002 quedó cancelado.» |

La solución del repo hace exactamente esto. Su salida, en `proyecto/evidencia/salida-solucion-dos_hilos.txt`, muestra los dos estados finales y 6 mensajes por hilo.

## Por qué 6 mensajes en cada hilo

Cada hilo tiene el pedido de la persona, dos pedidos del modelo, dos resultados y la respuesta final. Ninguno ve los mensajes del otro.

## Para llevarte

El checkpointer separa conversaciones. Todo lo que comparten, como un fake model o una variable global, puede mezclarlas.
