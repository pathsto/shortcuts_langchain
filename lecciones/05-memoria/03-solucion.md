# Variante

| Decisiones | Qué pasa | Intentos | A-1002 |
|---|---|---|---|
| `[True, True]` | Las dos pausas se resuelven; la segunda cancelación devuelve «ya estaba cancelado» | 2 | `cancelado` |
| `[True, False]` | La primera cancela; la segunda se rechaza y no corre | 1 | `cancelado` |
| `[True]` | La primera cancela; en la segunda pausa falta decisión y se lanza `FaltaConfirmacion` | 1 | `cancelado` |
| `[True, True, True]` | Corre igual que el primero y al final lanza `ValueError`: sobra 1 decisión | 2 | `cancelado` |
| `[True, "si"]` | `ValueError` antes de empezar: `"si"` no es booleano | 0 | `preparando` |

Fijate en el orden de los controles. El tipo se valida antes de tocar nada, pero la cantidad solo se sabe al final, cuando ya corrieron las herramientas. Por eso, con `[True, True, True]`, el error llega con el pedido ya cancelado.

# Transferencia

1. No. Cada pausa tiene su propio id y su propia decisión; un «sí» de ayer respondía a otra pregunta.
2. No. Mientras la segunda pausa no tenga respuesta, el pago no corre.
3. Rechazarla como un error. Una decisión que sobra indica que quien responde cree que hubo otra pregunta, y conviene revisarlo.

La regla es la misma que en la tienda: una pausa, un id, una decisión, en el mismo hilo.
