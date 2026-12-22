# Variante

| Versión | Qué hace | Cuándo | Formato | Qué devuelve |
|---|---|---|---|---|
| a | A medias: no dice qué devuelve | No | No | No |
| b | Sí | No | Sí, con ejemplo | Sí: el estado |
| c | No | Mal: «siempre» la haría correr de más | No | Vago |

Una versión completa de `cancelar_pedido`: «Cancela un pedido que sigue en preparación. Usala solo después de consultar el pedido y si la persona pidió cancelar. pedido_id: el código, por ejemplo A-1002. Devuelve ok y el motivo.»

La b es la del proyecto. No dice cuándo usarla, pero consultar no tiene efectos, así que usarla de más solo cuesta una vuelta.

# Transferencia

1. No dice qué formato tienen `turno_id` y `fecha`, cuándo usarla ni qué devuelve.
2. Se reprograma igual: la condición de 24 horas está solo en el texto y el código no la verifica.
3. Por ejemplo: «Cambia la fecha de un turno con al menos 24 horas de anticipación. Usala cuando la persona eligió una fecha nueva. turno_id: por ejemplo T-3301. fecha: AAAA-MM-DD HH:MM. Devuelve ok y, si no se pudo, el motivo.» En el código falta comprobar la anticipación al ejecutar y devolver `ok: False` con el motivo, como hace `Tienda.cancelar` con el estado.

La descripción es una promesa al modelo; la validación es la que la hace verdad.
