---
original: aa67ffbeb89a
---
# Three outcomes for the same question

An empty result does not mean Lucía declined cancellation. Follow the
edges from `START` and locate each result write.

Run this in `proyecto/codigo` with the dependencies in
`requirements.txt`. No API key is needed.

```python
from con_langgraph import correr

for i, vote in [("A-1001", True),
                ("A-1002", False),
                ("A-1002", True)]:
    questions, r, shop = correr(i, vote)
    print(len(questions), r, shop.registro)
```

## Read the result

A-1001 goes from `consultar` to `END`. Zero questions and `None`: nobody
wrote `resultado`. Each call to `correr` creates a fresh shop.

A-1002 gets one question. With `False`, `confirmar` uses `Command` to
store `no confirmado` and stop. With `True` it routes to `cancelar`.

Only the third log contains two operations. `StateGraph` combines partial
updates: writing the order does not erase its ID.
