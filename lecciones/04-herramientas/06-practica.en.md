---
original: de7dfde872d8
---
# Variant

With `cambiar_direccion` in `interrupt_on` and all three decisions, predict which address ends up stored on A-1002 and what the model receives:

1. The model asks for “9 Street no. 120” and Lucía answers `approve`.
2. The model asks for “9 Street no. 120” and Lucía answers `reject`.
3. The model asks for “9 Street no. 120” and Lucía answers `edit` with “9 Street no. 210”.
4. The model asks for the same address for A-1001 and Lucía approves.
5. Before any decision, what is in `tienda.pedidos["A-1002"]`?

# Transfer

You are asked for an `apply_coupon(pedido_id, code)` tool that takes 10 % off the total. Answer the three questions from the reading and decide:

1. Does it go in `interrupt_on`? With which decisions?
2. What should happen if the model applies the same coupon twice to the same order?
3. And if the order has already shipped?
