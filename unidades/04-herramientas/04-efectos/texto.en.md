---
original: 0ddbc89281b2
---
`consultar_pedido` can run a thousand times without changing anything. `cancelar_pedido` changes the world once. Treat them differently.

## Three safeguards for the one that changes

1. **Confirmation**: it goes in `interrupt_on`, as you saw in unit 1.
2. **Checking when acting**: `Tienda.cancelar` rereads the status right before cancelling. The LangGraph documentation asks for the same: after a long pause, reread prices, stock or rules before the side effect.
3. **Narrow scope**: the tool only cancels. A tool like “change any field of the order” would give the model more power than it needs.

==A tool that changes something checks the state when it acts, not when it was looked up.==

## In the project {ejemplo}

`con_langgraph.py` changes the order to “enviado” (shipped) during the pause. Lucía says “yes” and the result is `ok: False, motivo: ya está enviado`.

## Takeaway {llevarte}

Separate the tools that read from the ones that change, and give each one as little power as possible.
