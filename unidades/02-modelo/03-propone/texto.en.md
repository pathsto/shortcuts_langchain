---
original: 5bd8cd18e91b
---
When we say the model “uses” a tool, it is really writing a request. Look at the shape of that request.

## A call is data {ejemplo}

This is what the scripted double returned on the second turn of the case:

```python
AIMessage(content="", tool_calls=[{"name": "cancelar_pedido",
    "args": {"pedido_id": "A-1002"}, "id": "llamada_2"}])
```

It is a message with a name, some arguments and an identifier. Nothing has been cancelled yet. ==Your code sits between the model’s request and its execution==, and that is where the confirmation and the checks go.

## Why it matters

A model may request a tool that doesn’t exist, send malformed arguments or name someone else’s order. Since the request is data, you can review it before running it: the name, the arguments and whether it should happen at all.

## Takeaway {llevarte}

Treat every call the model requests as a request that hasn’t been fulfilled yet.
