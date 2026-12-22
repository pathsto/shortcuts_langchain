---
original: a0cb06697da0
---
A tool starts out as an ordinary function. `@tool` turns it into something the model can request.

## What @tool takes {ejemplo}

```python
@tool
def consultar_pedido(pedido_id: str) -> dict:
    """Devuelve el estado de un pedido por su id, por ejemplo A-1002."""
    return tienda.consultar(pedido_id)
```

The function’s name becomes the tool’s name. The docstring becomes its description. The type hints define the argument schema, and the documentation says they are required. It also recommends `snake_case` names, because some providers reject spaces or symbols.

## What the model sees

==The model only sees the name, the description and the schema; it doesn’t see your code.== If the description says one thing and the function does another, the model decides based on the description.

## Takeaway {llevarte}

A tool is a promise written in its description. Make the code keep it.
