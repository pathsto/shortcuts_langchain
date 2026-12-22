---
original: 5ed8035e18b0
---
# A decision for the shop

The shop needs predictable cancellations. Before choosing technology,
compare both versions on the same rejection and compute the fictional
cost of a thousand conversations.

Run this in `proyecto/codigo` with the dependencies in
`requirements.txt`. No API key is needed.

```python
import sin_framework as sf
import con_langchain as lc
from guiones import CONSULTA_Y_NO_CONFIRMA
from limites import tokens_simulados

g = CONSULTA_Y_NO_CONFIRMA
_, t1, _ = sf.conversacion(g, [False])
_, _, t2 = lc.conversacion(g, [False])
print(t1.registro, t2.registro)
print(round(tokens_simulados()[1] * 1000, 2))
```

## Read the result

Both log only the lookup. The manual version manages pending calls and
resumption. LangChain provides the loop and middleware, but both need the
shop rules.

One possible decision: interpret free text with an agent and execute
identified cancellations through a fixed graph. For the lookup agent,
starting with three model calls and two lookups per invocation allows a
second search and an answer.

US$6.30 describes the simulated three-turn scenario, not measured
rejection usage. Production still needs durable persistence, real
evaluations and a policy on what to trace.

Two checks that neither version implements are also missing: that the
proposed order is the requested one and that the person has permission
over it. They belong in the code, before acting. Confirmation does not
replace them.
