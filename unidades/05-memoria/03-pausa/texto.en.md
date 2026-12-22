---
original: 71b9f9f9112d
---
This is what the pause in `con_langchain.py` looks like, in `per_call` mode, the one the documentation recommends for new agents.

## The pause {ejemplo}

```python
pausa = agente.invoke(entrada, config=config, version="v2")
for i in pausa.interrupts:
    print(i.id, i.value["name"], i.value["args"])
```

With `version="v2"`, `invoke` returns an object with `value`, the state, and `interrupts`, the pending pauses. Each interrupt carries an `id` and a value with `type: "tool_approval"`, the call’s name and its arguments.

## The answer

```python
decision = {pausa.interrupts[0].id: {"type": "approve"}}
agente.invoke(Command(resume=decision), config=config, version="v2")
```

==Resuming means invoking the same thread again with the decision, not continuing a function that was left waiting.== Between the pause and the answer, your program can exit. The state stays in the checkpointer. Each pause gets its own decision: a “yes” does not carry over to the next one.

## Takeaway {llevarte}

A pause has an id. Answer it with that id, on the same thread.
