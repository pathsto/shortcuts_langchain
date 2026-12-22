Vas a correr el grafo, cambiar el mundo durante la pausa y comprobar la regla del nodo que vuelve a empezar. Las consignas completas están en `proyecto/practicas.md`, unidad 6.

## Corré y mirá {ejemplo}

```sh
python con_langgraph.py
```

Fijate en el cuarto caso: el pedido pasa a «enviado» mientras Lucía decide. Ella dice «sí» y el resultado es `ok: False`. Encontrá en el código qué línea lo evita.

## Predecí y comprobá

Abrí `proyecto/soluciones/codigo/efecto_antes_de_interrupt.py` sin correrlo. Escribí cuántos intentos de cancelar esperás con la respuesta «no» y en qué estado va a quedar el pedido. Después correlo y compará.

Para terminar, agregá a `con_langgraph.py` un nodo `avisar` que arme el mensaje final para Lucía a partir de `resultado`.

## Para llevarte {llevarte}

Una pausa larga cambia el mundo. El paso que actúa tiene que mirarlo de nuevo.
