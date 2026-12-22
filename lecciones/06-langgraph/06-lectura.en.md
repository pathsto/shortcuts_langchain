---
original: 8d1fdfef151a
---
# The parcel shipped while Lucía was deciding

Approval does not freeze the order. Compare identical approvals while
changing only what happens during the wait.

Run this in `proyecto/codigo` with the dependencies in
`requirements.txt`. No API key is needed.

```python
from con_langgraph import correr

for change in (None, "enviado"):
    q, r, t = correr("A-1002", True, change)
    print(len(q), r["ok"], r["motivo"])
    print(t.pedidos["A-1002"]["estado"])
```

## Read the result

Both cases have one question and one attempt. Without a change, `ok` is
true and the final state is `cancelado`.

After shipment, `Tienda.cancelar` rereads `self.pedidos` and returns `ya
está enviado`. The snapshot shown in the question is outdated.

To write a notification, distinguish the result reason from Lucía’s
intent. The wording should describe what actually changed.
