# Variante

1. 20: son dos operaciones con claves distintas.
2. 10: la segunda y la tercera encuentran la clave y devuelven el resultado guardado.
3. 10, y no es correcto quedarse callado. La misma clave llegó con otro monto: no es un reintento, es un error de quien llama. Lo más seguro es rechazarlo con un motivo claro. Stripe hace eso cuando una clave se reutiliza con parámetros distintos.

Para detectarlo, guardá también los argumentos junto con el resultado y comparalos antes de devolver lo guardado.

# Transferencia

| Acción | ¿Idempotente? | Cómo hacerla segura |
|---|---|---|
| a | Sí | Fijar a las 7 dos veces deja la alarma a las 7 |
| b | No | Cambiarla por una hora absoluta, por ejemplo `fijar_alarma("07:10")`, o usar una clave por pedido de posponer |
| c | Sí | Apagar una luz apagada no cambia nada |
| d | No | Una clave por pedido, por ejemplo con la fecha y el motivo, para reconocer el reintento |

La regla que se repite: las acciones que llevan a un estado final, como «cancelado», «7:00» o «apagado», suelen ser idempotentes. Las que suman o cuentan desde el estado actual necesitan una clave.
