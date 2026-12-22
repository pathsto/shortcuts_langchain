---
original: faab62310684
---
The model may request several tools in a single turn. How does it know which result belongs to which request?

## The identifier

Each request inside `tool_calls` carries an `id`. The `ToolMessage` with the result has that same value in `tool_call_id`. In the case, `llamada_2` is the cancellation request, and the shop’s result comes back with `tool_call_id="llamada_2"`.

==Every requested call needs a ToolMessage with the same id, even if it never ran.==

## When the answer is “no” {ejemplo}

If Lucía doesn’t confirm, the tool doesn’t run. Even so, `HumanInTheLoopMiddleware` writes a `ToolMessage` with `status="error"` and this text: “User rejected the tool call for `cancelar_pedido` with reason: La persona no confirmó la cancelación.” With that, the model knows nothing was cancelled and can say so.

## Takeaway {llevarte}

A request with no answer leaves the model guessing. Close every call, including the ones you reject.
