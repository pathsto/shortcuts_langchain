# Variante

Con `cambiar_direccion` en `interrupt_on` y las tres decisiones, predecí qué dirección queda guardada en A-1002 y qué recibe el modelo:

1. El modelo pide «Calle 9 nº 120» y Lucía responde `approve`.
2. El modelo pide «Calle 9 nº 120» y Lucía responde `reject`.
3. El modelo pide «Calle 9 nº 120» y Lucía responde `edit` con «Calle 9 nº 210».
4. El modelo pide la misma dirección para A-1001 y Lucía aprueba.
5. Antes de cualquier decisión, ¿qué hay en `tienda.pedidos["A-1002"]`?

# Transferencia

Te piden una herramienta `aplicar_cupon(pedido_id, codigo)` que descuenta un 10 % del total. Respondé las tres preguntas de la lectura y decidí:

1. ¿Va en `interrupt_on`? ¿Con qué decisiones?
2. ¿Qué debería pasar si el modelo aplica el mismo cupón dos veces al mismo pedido?
3. ¿Y si el pedido ya salió?
