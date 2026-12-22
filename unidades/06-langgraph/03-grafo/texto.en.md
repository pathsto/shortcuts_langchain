---
original: 46775003aacd
---
`con_langgraph.py` writes the cancellation as a three-node graph, with no model at all.

## The pieces {ejemplo}

```python
g = StateGraph(Estado)
g.add_node("consultar", consultar)
g.add_node("confirmar", confirmar)
g.add_node("cancelar", cancelar)
g.add_edge(START, "consultar")
g.add_conditional_edges("consultar", ruta_tras_consultar)
g.add_edge("cancelar", END)
grafo = g.compile(checkpointer=InMemorySaver())
```

`Estado` is a `TypedDict` with `pedido_id`, `pedido` and `resultado`. ==Each node is a function that receives the state and returns what to change.==

## The path

`ruta_tras_consultar` goes to `confirmar` only if the order is being prepared; otherwise it ends. `confirmar` returns `Command(goto="cancelar")` on a “yes” or ends on a “no”. The program’s output shows the four cases: yes, no, a shipped order and an order that ships during the pause.

## Takeaway {llevarte}

In a graph, you read the order of the steps in the code, not in a trace.
