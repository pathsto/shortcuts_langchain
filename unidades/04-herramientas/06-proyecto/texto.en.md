---
original: 1ad7a1309e6b
---
You will add a third tool to the agent in `con_langchain.py`: `cambiar_direccion(pedido_id, direccion)`. The full instructions are in `proyecto/practicas.en.md`, unit 4.

## What to do {ejemplo}

1. Add a method to `Tienda` that changes the address only if the order is still being prepared.
2. Define the tool with `@tool`, with a description that says when to use it and what format each argument takes.
3. Decide whether it goes in `interrupt_on` and with which decisions: `approve`, `edit`, `reject`.
4. Write a script where the model asks to change the address of A-1002, and a test that checks nothing changes before the confirmation.

## Before you start

Prepare an answer to this question: if the model asked to change the address of A-1001, which has already shipped, what should the tool return?

## Takeaway {llevarte}

Every new tool raises the same question: what it changes, who confirms and what happens if it repeats.
