---
original: 0a508b7472a7
---
# The missing cancellation run

Check rejection with the same callback used for approval. The script
proposes cancellation but middleware receives a negative decision for
that call.

Run this in `proyecto/codigo` with the dependencies in
`requirements.txt`. No API key is needed.

```python
from traza_local import TrazaLocal, Tienda, armar_agente
from con_langchain import decision_para
from guiones import CONSULTA_Y_NO_CONFIRMA, PEDIDO_CLIENTE
from langchain.messages import HumanMessage
from langgraph.types import Command

t = TrazaLocal()
a = armar_agente(CONSULTA_Y_NO_CONFIRMA, Tienda())
cfg = {"configurable": {"thread_id": "R"}, "callbacks": [t]}
p = a.invoke({"messages": [HumanMessage(PEDIDO_CLIENTE)]},
             config=cfg, version="v2")
d = {p.interrupts[0].id: decision_para(False)}
f = a.invoke(Command(resume=d), config=cfg, version="v2")
t.imprimir()
print([m.status for m in f.value["messages"] if m.type == "tool"])
```

## Read the result

First come model, lookup and model. On resume only the model appears in
the filtered view. `decision_para(False)` generates `reject` for the
pause ID.

Tool messages show `success` and `error`. The second conveys rejection
even though there is no cancellation run.

Compare with `python traza_local.py`: approval shows the tool before the
last model call. Identify the pause through `interrupts`, not a tool for
asking.
