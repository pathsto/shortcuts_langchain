---
original: 3259249caf9c
---
# From the thermos to an ID

“The thermos one” is not a shop key. Separate interpreting the request
from permission to act before starting the workflow.

Run this in `proyecto/codigo` with the dependencies in
`requirements.txt`. No API key is needed.

```python
from tienda import Tienda

def search(word):
    return [i for i, p in Tienda().pedidos.items()
            if p["cliente"] == "Lucía"
            and word in p["producto"].lower()]

print(search("termo"), search("mate"))
```

## Read the result

The literal filter returns `['A-1002']` and `['A-1001']`. Search terms
stay in Spanish to match the original catalog.

An agent might choose how to search for a synonym. This filter cannot.
One match identifies a candidate, not whether cancellation is allowed.

The fixed workflow checks status, asks only when appropriate and checks
again when acting. Different ways of asking for help can share one
procedure.
