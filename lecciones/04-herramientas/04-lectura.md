`consultar_pedido` puede correr mil veces sin cambiar nada. `cancelar_pedido` cambia el mundo una vez. Tratalas distinto.

# Caso: el pedido sale durante la pausa

Entre la consulta y el «sí» de Lucía pueden pasar minutos. `Tienda.cancelar` no confía en lo que se consultó antes: vuelve a leer el estado justo antes de actuar. Esto corre sin instalar nada, desde `proyecto/codigo/`:

```python
from tienda import Tienda

t = Tienda()
print(t.consultar("A-1002")["estado"])        # preparando
t.pedidos["A-1002"]["estado"] = "enviado"     # sale del depósito durante la pausa
print(t.cancelar("A-1002"))
# {'pedido_id': 'A-1002', 'ok': False, 'motivo': 'ya está enviado'}
```

`con_langgraph.py` hace lo mismo con un grafo: cambia el pedido a «enviado» durante la pausa, Lucía dice «sí» y el resultado es `ok: False` con «ya está enviado».

## Cuatro cuidados para la que cambia

1. **Confirmación**: va en `interrupt_on`. `consultar_pedido` está en `False`, porque solo lee.
2. **Validación al actuar**: la documentación de LangGraph pide lo mismo: después de una pausa larga, volver a leer precio, stock o reglas antes del efecto.
3. **Alcance chico**: la herramienta solo cancela. Una herramienta del tipo «modificar cualquier campo del pedido» le daría al modelo más poder del que necesita.
4. **Pedido y permiso**: antes de actuar, el código compara el pedido propuesto con el que la persona solicitó y comprueba que tenga permiso sobre él. La tienda de ejemplo no hace ninguna de las dos cosas, y la confirmación no las reemplaza.

La herramienta que cambia algo valida el estado en el momento de actuar, no cuando se consultó.

## Para llevarte

Separá las herramientas que leen de las que cambian, y dale a cada una el menor poder posible.
