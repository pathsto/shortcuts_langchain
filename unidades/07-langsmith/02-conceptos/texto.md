LangSmith organiza lo que registra en cuatro niveles. Los vas a reconocer en la traza casera del proyecto.

## Cuatro palabras

- **Run**: un paso, como una llamada al modelo o una herramienta. Equivale a un *span* de OpenTelemetry.
- **Traza**: todos los runs de una operación, unidos por un identificador común.
- **Hilo**: las trazas de una conversación de varios turnos, agrupadas con un metadato `thread_id`.
- **Trayectoria**: la misma conversación aplanada en una lista ordenada de mensajes.

==Un run es un paso; una traza, una invocación; un hilo, una conversación.==

## En la tienda {ejemplo}

La conversación de Lucía tiene dos invocaciones: la que termina en la pausa y la que sigue después del «sí». Son dos trazas del mismo hilo. `traza_local.py` lo confirma: registra dos trazas raíz.

## Para llevarte {llevarte}

Para entender un error, buscá la traza. Para entender una conversación, mirá el hilo.
