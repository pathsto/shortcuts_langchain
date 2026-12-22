# Variante

Lucía queda en pausa antes de cancelar A-1002 y el servidor se reinicia. Predecí qué pasa cuando contesta «sí» en cada configuración:

1. Agente con `InMemorySaver`; tienda real en una base de datos.
2. Estado guardado en `hilo-lucia.json`; tienda de juguete `Tienda()` en memoria. Antes del reinicio, otra conversación ya había cancelado A-1002.
3. Checkpointer persistente; tienda real. Durante el reinicio, el pedido salió del depósito.

# Transferencia

Un sitio de trámites guarda el avance de un formulario largo en la memoria del servidor. Tiene dos servidores y cada pedido puede caer en cualquiera.

1. ¿Qué le pasa a alguien que completó dos pasos y el tercero cae en el otro servidor?
2. ¿Qué cambia si el avance se guarda en una base compartida?
3. Caso borde: la persona vuelve después de tres meses. ¿Debería poder retomar?
