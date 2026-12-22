---
original: 433863a1bd3a
---
This is what the pause in `con_langchain.py` looks like, in `per_call` mode, the one the documentation recommends for new agents.

# Case: pause, save and resume with the id

```python
pausa = agente.invoke(entrada, config=config, version="v2")
for i in pausa.interrupts:
    print(i.id, i.value["name"], i.value["args"])
```

With `version="v2"`, `invoke` returns an object with `value`, the state, and `interrupts`, the pending pauses. Each interrupt carries an `id` and a value with `type: "tool_approval"`, the call’s name and its arguments. To answer:

```python
decision = {pausa.interrupts[0].id: {"type": "approve"}}
agente.invoke(Command(resume=decision), config=config, version="v2")
```

Resuming means invoking the same thread again with the decision, not continuing a function that was left waiting. Between the pause and the answer your program can end: the state stays in the checkpointer.

## One decision per pause

The `conversacion` function in `con_langchain.py` takes a list of decisions and uses each one only once:

| Moment | What it checks | What happens if it fails |
|---|---|---|
| Before starting | That each decision is `True` or `False` | `ValueError`, without touching the shop |
| At each pause | That an unused decision remains | `FaltaConfirmacion`, without resuming |
| At the end | That no decisions are left over | `ValueError`: “sobran N decisiones” (N decisions left over) |

With the `CONSULTA_Y_CANCELA` script and `[True]` there is one pause, the only decision is used and A-1002 ends up cancelled. A “yes” doesn’t serve for the next pause: if the model asks again, another decision is needed.

## Takeaway

A pause has an id. Answer it with that id, on the same thread, and with a decision of its own.
