# Variante

1. «Calle 9 nº 120». El modelo recibe `ok: True` con esa dirección.
2. Ninguna: la herramienta no corre y el modelo recibe el `ToolMessage` de rechazo.
3. «Calle 9 nº 210». La herramienta corre con los argumentos editados y el modelo recibe un aviso de que una persona reemplazó la llamada.
4. Ninguna: la tienda devuelve `ok: False` con «ya está enviado». La pausa existió, pero la validación al actuar decidió.
5. El pedido original, sin la clave `direccion`: nada cambia antes de la decisión.

El caso 3 es el que justifica `edit`: corregir es más rápido que rechazar y esperar que el modelo vuelva a pedir bien.

# Transferencia

| Pregunta | Respuesta para `aplicar_cupon` |
|---|---|
| ¿Qué cambia? | El total del pedido |
| ¿Quién confirma? | Depende del negocio; si el descuento es chico y reversible, podría no pausar |
| ¿Qué pasa si se repite? | Sin cuidado, descuenta dos veces: 10 % y otro 10 % |

1. Una opción razonable: en `interrupt_on` con `approve` y `reject`. `edit` no aporta mucho si el código es fijo.
2. Nada nuevo: la tienda tiene que recordar que el cupón ya se aplicó a ese pedido y devolver `ok: True` con «ya estaba aplicado», como `cancelar`.
3. `ok: False` con «ya está enviado», validado al ejecutar.

Fijate que la repetición se resuelve en la tienda y no en el modelo, igual que con `cancelar`.
