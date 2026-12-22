---
original: b9e9c42eab5c
---
A tool can run twice without anyone wanting it to: because of a retry, a double click or a way of resuming that repeats the step.

# Case: cancelling twice

The human-in-the-loop guide warns that, if you send several answers together and one is invalid, answering again can run the other tools twice. The LangGraph guide explains that, when resuming, the node runs again from the start. `Tienda.cancelar` is ready for that. Without installing anything, from `proyecto/codigo/`:

```python
from tienda import Tienda

t = Tienda()
print(t.cancelar("A-1002")["motivo"])  # cancelado ahora
print(t.cancelar("A-1002")["motivo"])  # ya estaba cancelado
print(t.pedidos["A-1002"]["estado"])   # cancelado
print(t.intentos_de_cancelar())        # ['A-1002', 'A-1002']
```

The reasons mean “cancelled now” and “was already cancelled”. There were two attempts and a single effect. The second time it returns `ok: True`, because what was asked for, that the order end up cancelled, is true.

An idempotent tool can be repeated without multiplying its effect.

## When the operation isn’t idempotent by nature

Cancelling leads to a final state. Adding points, charging or sending an email don’t: each repetition adds up. The way out is to identify the operation with a key and remember the ones already done, like the Stripe idempotency keys you saw in Failing well:

```python
class Points:
    def __init__(self):
        self.balance = {"Lucía": 0}
        self.done = {}  # operation key -> result

    def add(self, key, customer, points):
        if key in self.done:
            return self.done[key]
        self.balance[customer] += points
        self.done[key] = {"ok": True, "balance": self.balance[customer]}
        return self.done[key]

p = Points()
p.add("purchase-77", "Lucía", 10)
p.add("purchase-77", "Lucía", 10)  # retry: returns the same
print(p.balance)  # {'Lucía': 10}
```

## Takeaway

Design every tool with side effects assuming it will run twice at some point.
