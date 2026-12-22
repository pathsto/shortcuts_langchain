---
original: 3d7d20663f5b
---
The graph’s pause is written with a single function.

## Pausing {ejemplo}

```python
respuesta = interrupt({"pregunta": "¿Confirmás cancelar A-1002?",
                       "pedido": estado["pedido"]})
```

`interrupt()` stops the graph and hands that value to the caller: with `version="v2"`, it appears in `salida.interrupts`. The documentation asks for three things: a checkpointer, a `thread_id` and a value that can be converted to JSON.

## Resuming

```python
grafo.invoke(Command(resume=True), config=config, version="v2")
```

==Whatever you pass in Command(resume=...) is what interrupt() returns on resume.== That is why `True` or `False` beats text: in Python, `"no"` counts as true. The graph can wait indefinitely: meanwhile, the state stays saved in the checkpointer.

## Takeaway {llevarte}

`interrupt()` asks a question and `Command(resume=...)` brings back the answer.
