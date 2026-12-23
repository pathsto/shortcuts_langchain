---
original: f9812456bd62
---
# A pending question

To see the pause without the `correr` wrapper, invoke the same graph
twice. The first return carries the question, not the answer.

Run this in `proyecto/codigo` with the dependencies in
`requirements.txt`. No API key is needed.

```python
from con_langgraph import armar_grafo, Command
from tienda import Tienda

g = armar_grafo(Tienda())
cfg = {"configurable": {"thread_id": "L2"}}
data = {"pedido_id": "A-1002", "pedido": None, "resultado": None}
p = g.invoke(data, config=cfg, version="v2")
print(p.interrupts[0].value["pregunta"])
end = g.invoke(Command(resume=False), config=cfg, version="v2")
print(end.value["resultado"])
```

## Read the result

`interrupt` exposes a JSON-serializable dictionary. `InMemorySaver`
stores progress and `thread_id` identifies the thread within that store.

On resume, `interrupt` returns `False`. The node writes `no confirmado`.
There is no need to resend the initial data.

Keeping the thread name is not enough if closing the process discards the
in-memory store.
