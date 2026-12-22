---
original: 23d78573ed1b
---
# What a trace proves

The model requested cancellation. Did the request reach the shop?
LangSmith is a hosted service for observing and evaluating runs. A local
record suffices for this investigation.

Run this in `proyecto/codigo` with the dependencies in
`requirements.txt`. No API key is needed.

```python
from con_langchain import conversacion
from guiones import CONSULTA_Y_CANCELA

p, end, t = conversacion(CONSULTA_Y_CANCELA, [True])
print(len(p), t.registro)
print(t.pedidos["A-1002"]["estado"])
```

## Read the result

There is one pause, one lookup and one cancellation. Final status is
`cancelado`. The shop log counts operations, not how often the model
spoke.

Also run `python traza_local.py`. The callback shows the proposal before
the pause and execution afterward. The agent uses a script, not a
provider.

Observation explains the sequence. Middleware still enforces approval and
the shop still enforces the status rule.
