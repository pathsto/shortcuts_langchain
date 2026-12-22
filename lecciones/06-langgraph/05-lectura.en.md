---
original: f85a7ef8dc69
---
# Two attempts and one change

Resuming repeats the node that called `interrupt`, not all its
predecessors. Manually simulate the mistake of cancelling on entry to
that node.

Run this in `proyecto/codigo` with the dependencies in
`requirements.txt`. No API key is needed.

```python
from tienda import Tienda

t = Tienda()
for step in (1, 2):
    print(step, t.cancelar("A-1002")["motivo"])
print(t.intentos_de_cancelar())
```

## Read the result

The first entry prints `cancelado ahora`. The second prints `ya estaba
cancelado`. The list contains A-1002 twice.

Even though the operation is idempotent with respect to final state, the
first attempt already happened without permission. A later rejection
cannot undo it.

The real graph puts the effect in another node. Keep pauses in a stable
order and let the interruption reach the runtime without catching it.
