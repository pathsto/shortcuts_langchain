---
original: 79627e20a561
---
# Variant

1. A normal `ToolMessage` with `{"pedido_id": "A1002", "error": "no existe"}`. The argument is valid, so there is no validation error; the shop just can’t find the order. The model can ask for the right code.
2. An error `ToolMessage`: `pedido_id` is missing and validation fails before the function runs, as in case 1 of the file.
3. It stops with `ConnectionError`. It is case 2 of the file: without `@wrap_tool_call`, the model never finds out.
4. A normal `ToolMessage` with `ok: False` and “ya está enviado” (already shipped). It isn’t a technical failure: it is the shop saying no.

The useful question isn’t whether something went wrong, but in which layer: arguments, execution or business rule.

# Transfer

| Failure | What to do | Why |
|---|---|---|
| a | Let the model see it | It is an argument error it can fix by asking for the full address |
| b | Retry a few times, then alert | It is temporary and nothing has been sent yet |
| c | Stop and alert a person | Nobody knows whether it went out: retrying may send the notice twice |
| d | Let the model see it, as a result | It is a fact: it can ask the person for another address |

Case c is the cancellation that fails halfway. When you don’t know whether the effect happened, the model’s improvisation is the risk, not the fix.
