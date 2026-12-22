---
original: 27363773c5e7
---
# Try a variation

Start with the compiled graph and add:

```python
graph.invoke({"pedido_id": "A-1001", "pedido": None, "resultado": None},
             config={"configurable": {"thread_id": "L1"}})
```
Print `shop.registro` again.

Before running, predict which operation will be logged. Classify the ID,
the lookup and the choice to stop.

## Transfer check

A library looks up a copy before holding it. If it does not exist,
processing stops. Identify state, node and edge. Does building the
workflow count as a lookup?
