---
original: c5af0c100210
---
# Build a complete conversation in Python

So far you’ve examined one decision at a time. Now change the script and check the entire path without installing packages. From `proyecto/codigo/`, run `python3 sin_framework.py` to see the approval and rejection cases. In each, find the lookup, pause, decision and reply.

To isolate the lookup, remove the cancellation proposal. Each item in the script is one model reply. The first contains a request. The second ends the loop with an empty list of calls. Leave out that second reply and the loop goes back to the model after the lookup, exhausting the iterator.

```python
from sin_framework import conversacion

order = "A-1002"
script = [
    {"texto": "", "llamadas": [
        {"id": "q1", "nombre": "consultar_pedido",
         "args": {"pedido_id": order}}
    ]},
    {"texto": "I checked the order.", "llamadas": []},
]
state, shop, model = conversacion(script, [], pedido=f"Where is {order}?")
print(model.llamadas, shop.registro)
print([step[0] for step in state["traza"]])
print(state["respuesta"])
```

There are two model turns and just one lookup. The trace goes through model, tool, model and reply. The shop reports that the order is being prepared. There was no decision to make because neither message requested a cancellation.

# Two empty lists with different jobs

In the last message, an empty `llamadas` list means the model is done. In `conversacion`, an empty second argument means you supplied no decisions. If a pause occurs, the function raises `FaltaConfirmacion` before running that cancellation. To explicitly reject a single proposal use `[False]`. That lets the conversation continue to a final reply.

Keep the trace alongside the message so you can explain what happened. The fake model follows its script even if the customer’s text mentions a different order. That’s why the example uses the same variable in the message and the arguments.
