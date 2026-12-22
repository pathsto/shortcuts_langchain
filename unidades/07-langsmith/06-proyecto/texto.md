Vas a leer la traza casera del caso, compararla con la traza simulada de la unidad 1 y probar qué pasa con un rechazo. Las consignas completas están en `proyecto/practicas.md`, unidad 7.

## Corré y ubicá {ejemplo}

```sh
python traza_local.py
```

Para cada línea de la salida, anotá en qué invocación ocurrió y qué mensaje agregó a la conversación. Compará con la traza simulada de la unidad 1: ¿qué paso de aquella no existe en esta?

## Cambiá el caso

Copiá el bloque principal de `traza_local.py` y usá el guion `CONSULTA_Y_NO_CONFIRMA` con una decisión `reject`. Antes de correrlo, escribí qué runs esperás ver. Después buscá si aparece un run de `cancelar_pedido`.

## Para llevarte {llevarte}

Una traza cuenta lo que se ejecutó. Lo que se decidió no ejecutar aparece en los mensajes.
