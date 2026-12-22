---
original: f2621e999146
---
# Variant

1. It isn’t cancelled. The pause asks, but `Tienda.cancelar` rereads the status and returns `ok: False` with the reason “ya está enviado” (already shipped).
2. Nothing changes, but only because A-1003 was already cancelled: `Tienda.cancelar` returns `ok: True` with “ya estaba cancelado” (was already cancelled). Had it been in preparation, it would have been cancelled. Two checks are missing in the code before it acts:
   - **That it is the requested order.** Lucía asked for A-1002 and the model proposed A-1003.
   - **That Lucía has permission over that order.** A-1003 is Tomás’s.

   The project implements neither: `Tienda.cancelar` only looks at whether the order exists and what status it has. Lucía’s approval doesn’t replace them either, even if she reads carefully: confirming someone else’s order doesn’t give her permission over it.
3. It isn’t cancelled: the tool never runs and the model receives the rejection.
4. A-1002 is cancelled. Without instructions, the model skipped the lookup, but the pause still stood and Lucía decided. The code ensures there is confirmation, not that the model follows the order.

Case 2 is the attack from the reading: text that arrives through a tool nudges the model. There was no damage here because of the status A-1003 already had, not because of a check. In a real shop, the code compares the proposed order with the requested one and checks identity and permission before cancelling.

# Transfer

| Rule | Where it goes | Why |
|---|---|---|
| a | Instructions | If it fails, the cost is a less clear reply |
| b | Code | Moving money without confirmation can’t be undone |
| c | Instructions | It is tone, not safety |
| d | Both | The instructions lower the odds; the code has to check that the transfer is the one the customer asked for and that they have permission over the account |
| e | Code | The bank’s system checks it when executing, like `Tienda.cancelar` |

The deciding question is the same as in the shop: if the model didn’t listen, can the damage be undone? If it can’t, the rule goes in the code.
