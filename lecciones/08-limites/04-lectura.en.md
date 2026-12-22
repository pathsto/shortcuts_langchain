---
original: 7983042136e9
---
# The rule the dependency cannot supply

Remove the agent from the experiment. Who prevents cancellation after
shipment? Probe the business boundary directly using the standard
library.

Run this in `proyecto/codigo` with the dependencies in
`requirements.txt`. No API key is needed.

```python
from tienda import Tienda

t = Tienda()
for i in ("A-1001", "A-1002", "A-1002"):
    r = t.cancelar(i)
    print(r["ok"], r["motivo"])
```

## Read the result

The shipped order returns `False`. A-1002 yields `True` with `cancelado
ahora` and then `True` with `ya estaba cancelado`. No middleware was
involved.

The shop controls transitions but its method does not ask for
confirmation. The agent adds the pause. Calling the method directly
bypasses that protection.

Delegating the loop means maintaining versions. `requirements.txt` pins
LangChain 1.7.1 and LangGraph 1.3.5. Before upgrading, review changes and
treat deprecation warnings as errors in tests.
