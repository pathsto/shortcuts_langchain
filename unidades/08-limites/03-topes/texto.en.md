---
original: 6980146b1743
---
A model can get stuck requesting the same thing over and over. `limites.py` simulates that with the `BUCLE` script, which looks up A-1002 endlessly.

## Two caps

`ModelCallLimitMiddleware(run_limit=3, exit_behavior="end")` stops after three model calls per invocation. `ToolCallLimitMiddleware(tool_name="consultar_pedido", run_limit=2)` limits one tool. By default it uses `exit_behavior="continue"`: it blocks the call, tells the model with an error and lets it carry on.

## What happened {ejemplo}

Output from 22 December 2026:

```text
Tope de 3 llamadas al modelo: 3 pedidos de herramienta, 3 consultas llegaron a la tienda
Tope de 2 consultas y 5 llamadas al modelo: 5 pedidos de herramienta, 2 llegaron a la tienda
```

In the second case, the scripted model ignored the errors and kept asking. The model cap stopped it. ==A tool cap protects the tool; a model-call cap protects your budget.==

## Takeaway {llevarte}

Always set a cap on model calls, even if you trust the model.
