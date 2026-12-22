---
original: 5ac0e7ad2cd7
---
`consultar_pedido` can run a thousand times without changing anything. `cancelar_pedido` changes the world once. Treat them differently.

# Case: the order ships during the pause

Minutes can pass between the lookup and Lucía’s “yes”. `Tienda.cancelar` doesn’t trust what was looked up earlier: it rereads the status right before acting. This runs without installing anything, from `proyecto/codigo/`:

```python
from tienda import Tienda

t = Tienda()
print(t.consultar("A-1002")["estado"])        # preparando
t.pedidos["A-1002"]["estado"] = "enviado"     # leaves the warehouse during the pause
print(t.cancelar("A-1002"))
# {'pedido_id': 'A-1002', 'ok': False, 'motivo': 'ya está enviado'}
```

The reason `ya está enviado` means “already shipped”. `con_langgraph.py` does the same with a graph: it changes the order to “enviado” during the pause, Lucía says “yes” and the result is `ok: False` with “ya está enviado”.

## Four safeguards for the one that changes things

1. **Confirmation**: it goes in `interrupt_on`. `consultar_pedido` is set to `False`, because it only reads.
2. **Validation at action time**: the LangGraph documentation asks for the same: after a long pause, reread price, stock or rules before the effect.
3. **Small scope**: the tool only cancels. A tool like “modify any field of the order” would give the model more power than it needs.
4. **Order and permission**: before acting, the code compares the proposed order with the one the person requested and checks that they have permission over it. The example shop does neither, and confirmation doesn’t replace them.

The tool that changes something validates the state at the moment it acts, not when it was looked up.

## Takeaway

Separate the tools that read from the ones that change things, and give each one as little power as possible.
