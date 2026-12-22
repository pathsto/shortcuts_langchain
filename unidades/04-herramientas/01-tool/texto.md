Una herramienta empieza como una función común. `@tool` la convierte en algo que el modelo puede pedir.

## Lo que saca @tool {ejemplo}

```python
@tool
def consultar_pedido(pedido_id: str) -> dict:
    """Devuelve el estado de un pedido por su id, por ejemplo A-1002."""
    return tienda.consultar(pedido_id)
```

El nombre de la función pasa a ser el nombre de la herramienta. El docstring, su descripción. Las anotaciones de tipo definen el esquema de los argumentos, y la documentación dice que son obligatorias. También recomienda nombres en `snake_case`, porque algunos proveedores rechazan espacios o símbolos.

## Lo que ve el modelo

==El modelo solo ve el nombre, la descripción y el esquema; no ve tu código.== Si la descripción dice una cosa y la función hace otra, el modelo decide con la descripción.

## Para llevarte {llevarte}

Una herramienta es una promesa escrita en su descripción. Hacé que el código la cumpla.
