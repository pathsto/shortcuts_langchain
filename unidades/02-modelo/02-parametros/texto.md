Al crear un modelo podés fijar cómo responde y cuánto estás dispuesto a esperar.

## Cuatro parámetros

`temperature` controla cuánto varía la respuesta: cuanto más baja, más predecible. `max_tokens` limita el largo de la respuesta. `timeout` corta la espera después de los segundos que indiques. `max_retries` reintenta ante cortes de red o límites de uso. Según la documentación vigente, vale 6 por defecto y espera cada vez más entre intentos.

==Los reintentos repiten la llamada al modelo, no tus herramientas.==

## En la tienda {ejemplo}

Para un asistente que consulta pedidos conviene una temperatura baja, porque querés la misma decisión ante el mismo pedido. Un `timeout` corto evita que Lucía espere un minuto frente a la pantalla. Y como cada reintento puede cobrarse, conviene saber cuántos hay.

## Para llevarte {llevarte}

Fijá la temperatura, el tope y la espera a propósito: dejar los valores por defecto también es una decisión.
