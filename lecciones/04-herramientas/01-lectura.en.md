---
original: a56012a1f22b
---
A tool starts out as an ordinary function. `@tool` turns it into something the model can request.

# Case: what @tool extracts from consultar_pedido

With LangChain installed, from `proyecto/codigo/`:

```python
from langchain.tools import tool
from tienda import Tienda

tienda = Tienda()

@tool
def consultar_pedido(pedido_id: str) -> dict:
    """Devuelve el estado de un pedido por su id, por ejemplo A-1002."""
    return tienda.consultar(pedido_id)

print(consultar_pedido.name)         # consultar_pedido
print(consultar_pedido.description)  # Devuelve el estado de un pedido por su id, ...
print(consultar_pedido.args)         # {'pedido_id': {'title': 'Pedido Id', 'type': 'string'}}
print(consultar_pedido.invoke({"pedido_id": "A-1002"})["estado"])  # preparando
```

The docstring, kept as in the project, means “Returns the status of an order by its id, for example A-1002.”

| From the function | Becomes | The model sees it |
|---|---|---|
| The name `consultar_pedido` | The tool’s name | Yes |
| The docstring | The description | Yes |
| `pedido_id: str` | The argument schema | Yes |
| The body | What runs | No |

The documentation says type annotations are required, because they define the schema. It also recommends `snake_case` names: some providers reject spaces or symbols.

## What the model sees

The model only sees the name, the description and the schema; it doesn’t see your code. If the description says one thing and the function does another, the model decides based on the description. And every argument that appears in the schema is something the model can choose.

The signature can also have a `runtime: ToolRuntime` parameter, which isn’t an argument for the model. LangChain injects it when the tool runs, leaves it out of the schema and the model doesn’t see it. That is how data supplied by your application arrives, such as the person’s identity.

## Takeaway

A tool is a promise written in its description. Make the code keep it, and don’t give the model arguments it shouldn’t control.
