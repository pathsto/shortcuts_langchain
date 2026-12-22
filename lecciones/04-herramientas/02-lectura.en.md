---
original: 5db7f1d3e8e5
---
A tool’s description is part of the model’s instructions. Write it for someone who doesn’t know your shop.

# Case: two descriptions from the same project

In `con_langchain.py`, `cancelar_pedido` says: “Cancela un pedido que sigue en preparación.” (Cancels an order that is still being prepared.) In the unit’s solution, `cambiar_direccion` says, translated:

```text
Changes the delivery address of an order that is still being prepared.
Use it only after looking up the order and when the person gave the new address.
pedido_id: the code, for example A-1002. direccion: street, number and town.
Returns ok and, if it couldn't, the reason.
```

Compare them with four questions:

| Question | `cancelar_pedido` | `cambiar_direccion` |
|---|---|---|
| What does it do? | Yes | Yes |
| When to use it? | No | Yes: after looking up and with the new address |
| What format does each argument have? | No | Yes, with an example |
| What does it return? | No | Yes: `ok` and the reason |

The first is enough for this course because the model is a scripted double. With a real model, the second makes it more likely to use the tool at the right moment and with the argument written correctly. In “Building effective agents”, Anthropic suggests giving those definitions as much care as the rest of the instructions.

## What the description doesn’t do

A good description improves the model’s decisions, but it doesn’t replace validation. Whether the order is still being prepared is checked by `Tienda.cancelar`, not by the text. If the description promises a condition, the code still has to check it.

## Takeaway

Write what it does, when to use it, what it takes and what it returns. Then check it in the code.
