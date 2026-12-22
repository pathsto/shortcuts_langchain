---
original: 9ad71c856e10
---
# Variant

1. `{'pedido_id': 'A-1002', 'ok': True, 'motivo': 'cancelado ahora'}` (cancelled now). A-1002 becomes `cancelado`.
2. `{'pedido_id': 'A-1001', 'ok': False, 'motivo': 'ya está enviado'}` (already shipped). Nothing changes.
3. `{'pedido_id': 'A-9999', 'ok': False, 'motivo': 'no existe'}` (doesn’t exist). Nothing changes.
4. `{'pedido_id': 'A-1002', 'ok': True, 'motivo': 'ya estaba cancelado'}` (was already cancelled). The shop read the new status, not the one from the lookup.
5. `pedidos` stays the same. `registro` gets ten `("consultar", "A-1001")` entries: reading doesn’t change the orders, even if it gets logged.

In case 4, if the shop had used what was looked up, it would have tried to cancel something that was no longer being prepared.

# Transfer

| Tool | Reads or changes | In `interrupt_on`? | What it rereads |
|---|---|---|---|
| a | Reads | No | Nothing |
| b | Changes | Yes | That the seat is still free and the showtime hasn’t started |
| c | Changes, with little risk | Not needed | Nothing important: marking it twice does no harm |
| d | Changes | Yes, but better to redesign it | Everything, and it still gives too much power |

Edge case: c changes something, but its effect is small and reversible, so a pause would only get in the way. d is better split into small tools, like `change_seat`, just as the shop has `cancelar_pedido` and not “modify order”.
