---
original: 6919d5622e1c
---
# Variant

1. “9 Street no. 120”. The model receives `ok: True` with that address.
2. None: the tool doesn’t run and the model receives the rejection `ToolMessage`.
3. “9 Street no. 210”. The tool runs with the edited arguments and the model receives a note that a person replaced the call.
4. None: the shop returns `ok: False` with “ya está enviado” (already shipped). The pause happened, but validation at action time decided.
5. The original order, without the `direccion` key: nothing changes before the decision.

Case 3 is what justifies `edit`: correcting is faster than rejecting and hoping the model asks properly next time.

# Transfer

| Question | Answer for `apply_coupon` |
|---|---|
| What changes? | The order’s total |
| Who confirms? | It depends on the business; if the discount is small and reversible, it might not pause |
| What happens if it repeats? | Without care, it discounts twice: 10 % and another 10 % |

1. A reasonable option: in `interrupt_on` with `approve` and `reject`. `edit` adds little if the code is fixed.
2. Nothing new: the shop has to remember that the coupon was already applied to that order and return `ok: True` with “already applied”, like `cancelar`.
3. `ok: False` with “ya está enviado”, checked at execution time.

Notice that the repetition is handled in the shop and not in the model, just as with `cancelar`.
