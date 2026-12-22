Vas a sumar una tercera herramienta al agente: `cambiar_direccion(pedido_id, direccion)`. Las consignas completas están en `proyecto/practicas.md`, unidad 4.

# Caso: diseñar cambiar_direccion con las tres preguntas

Cada herramienta nueva trae las mismas preguntas: qué cambia, quién confirma y qué pasa si se repite.

| Pregunta | Respuesta para `cambiar_direccion` |
|---|---|
| ¿Qué cambia? | La dirección de un pedido, solo si sigue en preparación |
| ¿Quién confirma? | Lucía, con `approve`, `edit` o `reject` |
| ¿Qué pasa si se repite? | Nada nuevo: fijar la misma dirección dos veces deja la misma dirección |

El método de la tienda copia la forma de `cancelar`: vuelve a leer el estado y solo actúa si el pedido sigue en preparación.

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

Este método acepta cualquier `pedido_id`, y la solución del repo también. No compara el pedido con el que la persona solicitó ni comprueba que tenga permiso sobre él. En una tienda real, esos dos controles van en el código antes de cambiar la dirección. La aprobación de Lucía no los reemplaza.

En `interrupt_on` va con las tres decisiones:

```python
"cambiar_direccion": {"allowed_decisions": ["approve", "edit", "reject"]},
```

`edit` tiene sentido acá y no en cancelar: la persona puede corregir un número de calle antes de que se aplique. En la solución del repo, el modelo pide «Av. Siempreviva 742» y Lucía la corrige a 744. La salida guardada en `proyecto/evidencia/salida-solucion-cambiar_direccion.txt` muestra que se guardó la corregida y que, para A-1001, la tienda devuelve `ok: False` con «ya está enviado».

## Antes de empezar

Prepará una respuesta: si el modelo pidiera cambiar la dirección de A-1001, que ya salió, ¿qué debería devolver la herramienta?

## Para llevarte

Cada herramienta nueva trae la misma pregunta: qué cambia, quién confirma y qué pasa si se repite.
