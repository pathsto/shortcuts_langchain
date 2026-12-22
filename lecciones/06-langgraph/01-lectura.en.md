---
original: 48a45a5fe6c2
---
# A graph without a model

Lucía has identified A-1002. Reading the order tells us whether to ask
for confirmation. LangGraph coordinates that work without generating a
single word.

Run this in `proyecto/codigo` with the dependencies in
`requirements.txt`. No API key is needed.

```python
from con_langgraph import armar_grafo
from tienda import Tienda

shop = Tienda()
graph = armar_grafo(shop)
print(type(graph).__name__)
print(graph.checkpointer is not None)
print(shop.registro)
```

## Read the result

You get `CompiledStateGraph` and `True`. Compilation connects the pieces
and sets up state storage. Nobody has queried the shop yet.

State carries `pedido_id`, `pedido` and `resultado`. The `consultar` node
supplies the order. A conditional edge reads that value to select the
next node.

`create_agent` also returns a compiled graph. The difference is who picks
the next step: here you can read the rule without asking a model.
