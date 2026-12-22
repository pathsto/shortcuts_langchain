---
original: adcfc7cfaf28
---
You will add a third tool to the agent: `cambiar_direccion(pedido_id, direccion)`, which changes an order’s delivery address. The full instructions are in `proyecto/practicas.en.md`, unit 4.

# Case: designing cambiar_direccion with the three questions

Every new tool brings the same questions: what changes, who confirms and what happens if it repeats.

| Question | Answer for `cambiar_direccion` |
|---|---|
| What changes? | An order’s address, only if it is still being prepared |
| Who confirms? | Lucía, with `approve`, `edit` or `reject` |
| What happens if it repeats? | Nothing new: setting the same address twice leaves the same address |

The shop method copies the shape of `cancelar`: it rereads the status and only acts if the order is still being prepared.

```python
def cambiar_direccion(self, pedido_id, direccion):
    self.registro.append(("cambiar_direccion", pedido_id))
    pedido = self.pedidos.get(pedido_id)
    if pedido is None:
        return {"pedido_id": pedido_id, "ok": False, "motivo": "no existe"}
    if pedido["estado"] != "preparando":
        return {"pedido_id": pedido_id, "ok": False, "motivo": f"ya está {pedido['estado']}"}
    pedido["direccion"] = direccion
    return {"pedido_id": pedido_id, "ok": True, "direccion": direccion}
```

This method accepts any `pedido_id`, and so does the repo’s solution. It doesn’t compare the order with the one the person requested or check that they have permission over it. In a real shop, those two checks go in the code before the address changes. Lucía’s approval doesn’t replace them.

In `interrupt_on` it goes with all three decisions:

```python
"cambiar_direccion": {"allowed_decisions": ["approve", "edit", "reject"]},
```

`edit` makes sense here and not for cancelling: the person can fix a street number before it is applied. In the repo’s solution, the model asks for “Av. Siempreviva 742” and Lucía corrects it to 744. The output saved in `proyecto/evidencia/salida-solucion-cambiar_direccion.txt` shows that the corrected one was stored and that, for A-1001, the shop returns `ok: False` with “ya está enviado” (already shipped).

## Before you start

Prepare an answer: if the model asked to change the address of A-1001, which has already shipped, what should the tool return?

## Takeaway

Every new tool brings the same question: what changes, who confirms and what happens if it repeats.
