---
original: c684ab7da9e4
---
A tool may run twice without anyone wanting it to: a retry, a double click or a way of resuming that repeats the step.

## Where repeats show up

The human-in-the-loop guide warns that if you send several answers together and one is invalid, answering again may run the other tools twice. The LangGraph guide explains that on resume, the node runs again from the start. You will see that in action in unit 6.

==An idempotent tool can be repeated without multiplying its effect.==

## In the shop {ejemplo}

If `Tienda.cancelar` receives an order that is already cancelled, it returns `ok: True` and the reason “ya estaba cancelado” (already cancelled), without touching anything else. For payments, the idea is the same one you saw in Failing well with Stripe’s idempotency keys: identify the operation so retries can be recognised.

## Takeaway {llevarte}

Design every tool with side effects assuming it will run twice one day.
