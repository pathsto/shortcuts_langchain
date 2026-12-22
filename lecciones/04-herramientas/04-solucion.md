# Variante

1. `{'pedido_id': 'A-1002', 'ok': True, 'motivo': 'cancelado ahora'}`. A-1002 pasa a `cancelado`.
2. `{'pedido_id': 'A-1001', 'ok': False, 'motivo': 'ya está enviado'}`. No cambia nada.
3. `{'pedido_id': 'A-9999', 'ok': False, 'motivo': 'no existe'}`. No cambia nada.
4. `{'pedido_id': 'A-1002', 'ok': True, 'motivo': 'ya estaba cancelado'}`. La tienda leyó el estado nuevo, no el de la consulta.
5. `pedidos` queda igual. `registro` suma diez entradas `("consultar", "A-1001")`: leer no cambia los pedidos, aunque quede anotado.

En el caso 4, si la tienda hubiera usado lo que se consultó, habría intentado cancelar algo que ya no estaba en preparación.

# Transferencia

| Herramienta | Lee o cambia | ¿En `interrupt_on`? | Qué vuelve a leer |
|---|---|---|---|
| a | Lee | No | Nada |
| b | Cambia | Sí | Que la butaca siga libre y la función no haya empezado |
| c | Cambia, con poco riesgo | No hace falta | Nada importante: marcarlo dos veces no daña |
| d | Cambia | Sí, pero mejor rediseñarla | Todo, y aun así le da demasiado poder |

Caso borde: c cambia algo, pero su efecto es chico y reversible, así que una pausa solo molestaría. d conviene partirla en herramientas chicas, como `cambiar_butaca`, igual que la tienda tiene `cancelar_pedido` y no «modificar pedido».
