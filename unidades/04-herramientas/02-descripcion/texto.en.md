---
original: 1d2f40d98548
---
A tool’s description is part of the model’s instructions. Write it for someone who doesn’t know your shop.

## Two versions {ejemplo}

Poor: “Cancels.”

Better: “Cancels an order that is still being prepared. Use it only after looking up the order. pedido_id: the code, for example A-1002. Returns ok and the reason.”

The second one says when to use it, what format the argument has and what result to expect. In “Building effective agents”, Anthropic suggests giving those definitions as much care as the rest of the instructions.

## What the description doesn’t do

A good description makes it more likely that the model chooses well. ==Describing a tool well improves the model’s choices, but it doesn’t replace validation.== `Tienda.cancelar` is what checks that the order is still being prepared, not the text.

## Takeaway {llevarte}

Write what it does, when to use it and what it takes. Then check it in the code.
