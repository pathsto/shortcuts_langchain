---
original: 0ea6e45561c6
---
A-1001 shows up as shipped. The data changed while the path stayed at two turns, one lookup and zero pauses. The requested operation determines whether the loop pauses.

For A-1002 the first turn requests the lookup. The second pauses and consumes the rejection. The third pauses again because it’s a separate request. Only then does the loop consume the approval and call the shop to cancel. The fourth turn supplies the final text.

```python
from guiones import INSISTE
from sin_framework import conversacion, FaltaConfirmacion

state, shop, model = conversacion(INSISTE, [False, True])
assert model.llamadas == 4
assert [p[1] for p in state["traza"] if p[0] == "decision"] == [False, True]
assert sum(p[0] == "pausa" for p in state["traza"]) == 2
assert shop.registro == [("consultar", "A-1002"), ("cancelar", "A-1002")]
assert shop.pedidos["A-1002"]["estado"] == "cancelado"

try:
    conversacion(INSISTE, [False])
except FaltaConfirmacion:
    print("Missing the second decision")
else:
    raise AssertionError
```

With just one rejection the second pause is unresolved. The function stops before canceling. Reusing the rejection would hide a missing decision. In another case, reusing an approval could allow two actions on a single permission. The final status alone would also miss two attempts on the same order. That’s why we check the entire log.

# Check the same case in LangChain

With the dependencies installed, repeat the two decisions. The agent returns pauses, a result and the shop. Count the AI messages to recover the number of turns. Compare the shop log with the plain Python run. This time the middleware handles the pauses.

```python
from con_langchain import conversacion
from guiones import INSISTE

pauses, result, shop = conversacion(INSISTE, [False, True])
assert len(pauses) == 2
assert sum(m.type == "ai" for m in result.value["messages"]) == 4
assert shop.registro == [("consultar", "A-1002"), ("cancelar", "A-1002")]
assert shop.pedidos["A-1002"]["estado"] == "cancelado"
```
