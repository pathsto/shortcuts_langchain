`errores_herramienta.py` prueba dos fallas distintas con LangChain 1.7.1 y sin middleware de errores. Lo corrimos el 22 de diciembre de 2026.

## Dos fallas, dos resultados {ejemplo}

1. **Argumentos inválidos.** El modelo manda `id` en vez de `pedido_id`. La validación falla y el modelo recibe un `ToolMessage` con `status="error"` que explica qué falta. Puede corregirse en la vuelta siguiente.
2. **Falla adentro.** La tienda no responde y la función lanza `ConnectionError`. La ejecución se corta con esa excepción y el modelo nunca se entera.

## Elegir qué ve el modelo

Para convertir excepciones en mensajes, la documentación muestra un middleware con `@wrap_tool_call` que atrapa el error y devuelve un `ToolMessage`. Para reintentar hay un `ToolRetryMiddleware`. ==Decidí qué errores ve el modelo y cuáles cortan la ejecución.== Si una cancelación falla a medias, cortar y avisar puede ser más seguro que dejar que el modelo improvise.

## Para llevarte {llevarte}

Probá cómo falla cada herramienta antes de que falle con un cliente real.
