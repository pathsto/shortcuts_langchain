---
original: bc14f3049e2d
---
# Try a variation

Use `"cancelado"` as the change during the pause with `True`. Then trace
A-1001 without a change.

Design an `avisar` node covering both cases and rejection. Which paths
should reach it and what field would you add to `Estado`?

## Predict before running

Open `proyecto/soluciones/codigo/efecto_antes_de_interrupt.py` without
running it. Write down how many cancellation attempts you expect with a
“no” and what status the order ends up in. Then run it from that folder
and compare. This lesson’s question returns to your prediction.

## Transfer check

A seat becomes occupied during booking confirmation. What should the
final step check if it belongs to this booking or another?
