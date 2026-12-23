Vas a atender a dos clientes ficticios con el mismo agente: Lucía quiere cancelar A-1002 y Tomás, A-1004. Las consignas completas están en `proyecto/practicas.md`, unidad 5.

## Qué tenés que hacer {ejemplo}

1. Agregá a la tienda el pedido A-1004 de Tomás, en preparación.
2. Invocá el agente con `thread_id="lucia"` y después con `thread_id="tomas"`. Los dos quedan en pausa.
3. Retomá al revés: primero Tomás dice «no» y después Lucía dice «sí».
4. Comprobá que A-1002 quedó cancelado, que A-1004 sigue en preparación y que cada hilo tiene sus propios mensajes.

## La trampa

El fake model tiene una sola lista de respuestas y no sabe de hilos. Antes de correr, escribí en qué orden se van a pedir las respuestas. Si el orden está mal, el modelo de mentira le va a contestar a Lucía lo que era para Tomás.

## Para llevarte {llevarte}

El checkpointer separa conversaciones. Todo lo que comparten, como un fake model o una variable global, puede mezclarlas.
