# Una impresión corta puede ocultar una copia larga

El resultado de una consulta contiene más que el estado del pedido.
Compará las claves del original con una vista mínima para diagnosticar el
enrutamiento.

Ejecutá el ejemplo en `proyecto/codigo` con las dependencias de
`requirements.txt`. No necesitás clave de API.

```python
from tienda import Tienda

for i in ("A-1002", "X"):
    fila = Tienda().consultar(i)
    print(sorted(fila))
    print({"estado": fila.get("estado")})
```

## Cómo leer el resultado

A-1002 incluye `cliente`, `producto` y `pedido_id` además de `estado`. La
vista conserva solo `preparando`. Para X muestra `None`, no el mensaje de
error.

`TrazaLocal.imprimir` recorta la salida visible a 70 caracteres.
`on_tool_end` ya guardó el contenido en `runs`. Recortar al mostrar no
elimina la copia.

Definí qué campos hacen falta antes de guardar. Revisá también entradas y
metadatos. Ocultar salidas con `LANGSMITH_HIDE_OUTPUTS` no limpia un
callback propio.
