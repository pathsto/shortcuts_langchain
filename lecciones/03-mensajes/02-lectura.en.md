---
original: 66ccac5f19e9
---
The model may request several tools in a single turn. What ties each result to its request is an identifier, not the order in which they arrive.

# Case: pairing requests and results

Each request inside `tool_calls` carries an `id`. The `ToolMessage` that answers it has that same value in `tool_call_id`. In case 1, `llamada_2` is the cancellation request, and the shop’s result comes back with `tool_call_id="llamada_2"`.

The project uses that rule to know which actions really happened. The `emparejar` function in `veracidad.py` only uses the standard library. From `proyecto/codigo/`:

```python
from veracidad import emparejar

eventos = [
    ("llamadas", [("llamada_1", "consultar_pedido", "A-1002")]),
    ("resultado", "llamada_1", {"estado": "preparando"}),
    ("llamadas", [("llamada_2", "cancelar_pedido", "A-1002")]),
    ("resultado", "llamada_2", {"ok": True, "motivo": "cancelado ahora"}),
]
print(emparejar(eventos))
```

It returns two actions, in the order the results arrived: `("consultar_pedido", "A-1002", {...})` and `("cancelar_pedido", "A-1002", {...})`. These are the rules it applies:

- Within a turn, each id is unique.
- A result consumes its pending call and isn’t reused.
- An id can be repeated in another turn only if its earlier call already got a result.
- A result with no pending call stops with `LlamadasAmbiguas` instead of guessing.
- A call with no result, like an open pause, doesn’t count as an action.

## When the answer is “no”

If Lucía doesn’t confirm, the tool doesn’t run, but the request still gets an answer. `HumanInTheLoopMiddleware` writes a `ToolMessage` with `status="error"` and this text: “User rejected the tool call for `cancelar_pedido` with reason: La persona no confirmó la cancelación.” With that, the model knows nothing was cancelled and can say so.

## Takeaway

Every requested call needs a ToolMessage with the same id, even if it never ran. Close the ones you reject too.
