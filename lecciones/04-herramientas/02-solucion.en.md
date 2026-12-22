---
original: 2c4b761e89a0
---
# Variant

| Version | What it does | When | Format | What it returns |
|---|---|---|---|---|
| a | Partly: it doesn’t say what it returns | No | No | No |
| b | Yes | No | Yes, with an example | Yes: the status |
| c | No | Wrong: “always” would make it run too often | No | Vague |

A complete version for `cancelar_pedido`: “Cancels an order that is still being prepared. Use it only after looking up the order and if the person asked to cancel. pedido_id: the code, for example A-1002. Returns ok and the reason.”

b is the project’s description. It doesn’t say when to use it, but looking up has no side effects, so using it too often only costs a turn.

# Transfer

1. It doesn’t say what format `appointment_id` and `date` have, when to use it or what it returns.
2. It gets rescheduled anyway: the 24-hour condition lives only in the text and the code doesn’t check it.
3. For example: “Changes the date of an appointment with at least 24 hours’ notice. Use it when the person chose a new date. appointment_id: for example T-3301. date: YYYY-MM-DD HH:MM. Returns ok and, if it couldn’t, the reason.” The code is missing a notice check at execution time that returns `ok: False` with the reason, as `Tienda.cancelar` does with the status.

The description is a promise to the model; validation is what makes it true.
