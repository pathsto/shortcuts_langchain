---
original: 603631701815
---
# Variant

For each function decorated with `@tool`, predict the `name`, the description and the arguments the model sees. Point out what problem it has.

```python
@tool
def view_status(order_ref: str) -> dict:
    """Returns the status of an order."""
    return tienda.consultar(order_ref)

@tool
def void(pedido_id: str) -> dict:
    return tienda.cancelar(pedido_id)

@tool
def review_order(pedido_id: str) -> dict:
    """Looks up an order without changing anything."""
    return tienda.cancelar(pedido_id)
```

# Transfer

A library wants its agent to renew loans. It already has this function:

```python
def renew(member_id: str, book_id: str, force: bool = False) -> dict:
    """Renews a loan for 14 days if nobody has placed a hold on the book.
    With force=True it renews even if there are holds."""
    ...
```

1. If you add `@tool` as is, which arguments does the model see?
2. What could happen with `force`? And with `member_id`, which decides whose loan it is?
3. Write the tool you would expose. The application already knows which member is signed in.
