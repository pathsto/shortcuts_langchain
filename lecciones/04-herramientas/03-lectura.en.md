---
original: f0583a6efc97
---
A tool can fail in two very different ways, and LangChain doesn’t treat them the same. `errores_herramienta.py` tests both with LangChain 1.7.1 and no error middleware.

# Case: two failures, two outcomes

The file defines a `consultar_pedido` that always raises `ConnectionError("la tienda no responde")` (the shop isn’t responding) and has a model double request it. With LangChain installed, run it with `python errores_herramienta.py`. The output is in `proyecto/evidencia/salida-errores_herramienta.txt`:

```text
1. Argumentos inválidos -> ToolMessage status=error: Error invoking tool 'consultar_pedido' with kwargs {'id': 'A-1002'} with error: ...
2. Falla adentro       -> excepción ConnectionError: la tienda no responde
```

| Failure | What happens | Who finds out |
|---|---|---|
| The model sends `id` instead of `pedido_id` | Argument validation fails before the function runs | The model, with an error `ToolMessage`; it can correct itself on the next turn |
| The function raises `ConnectionError` | Execution stops with the exception | Your program; the model never finds out |

There is a third situation that isn’t a failure: `tienda.consultar("A-9999")` returns `{"pedido_id": "A-9999", "error": "no existe"}` (doesn’t exist). It is a normal result and reaches the model like any other.

## Choosing what the model sees

To turn an exception into a message, the documentation shows a middleware with `@wrap_tool_call` that catches it and returns a `ToolMessage`. A sketch, which we didn’t run:

```python
from langchain.agents.middleware import wrap_tool_call
from langchain.messages import ToolMessage

@wrap_tool_call
def shop_down(request, handler):
    try:
        return handler(request)
    except ConnectionError:
        return ToolMessage("The shop isn't responding. Try again later.",
                           tool_call_id=request.tool_call["id"], status="error")
```

For retries there is `ToolRetryMiddleware`. Decide which errors the model sees and which ones stop execution. If a cancellation fails halfway, stopping and alerting can be safer than letting the model improvise.

## Takeaway

Test how each tool fails before it fails with a real customer.
