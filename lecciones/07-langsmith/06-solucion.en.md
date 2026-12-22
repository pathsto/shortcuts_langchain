---
original: 8b7c0da53a26
---
# Check your prediction

There are no attempts before resuming. Approval yields `consultar_pedido`
and `cancelar_pedido`, two `success` messages and one attempt for A-1002.

Rejection retains the lookup and leaves zero attempts. The `error`
message reflects the decision, not a shop exception.

## Applying the rule

Find the decision and publisher start. Denial blocks that start. Approval
followed by a failed attempt leaves execution evidence. With an
incomplete capture, absence alone is inconclusive.
