# Detené la escena antes de cancelar

En el segundo turno llega una solicitud. Leé sus tres partes. `name` identifica la operación, `args` señala sobre qué pedido y `id` permite asociar el resultado a esta solicitud concreta. Dos solicitudes sobre A-1002 pueden tener identificadores distintos.

```python
from con_langchain import a_mensajes, conversacion
from guiones import CONSULTA_Y_CANCELA

llamada = a_mensajes(CONSULTA_Y_CANCELA)[1].tool_calls[0]
print(llamada["name"], llamada["args"], llamada["id"])
for decision in [False, True]:
    pausas, final, tienda = conversacion(CONSULTA_Y_CANCELA, [decision])
    print(len(pausas), tienda.intentos_de_cancelar(),
          tienda.pedidos["A-1002"]["estado"])
```

La primera línea identifica `cancelar_pedido`, A-1002 y `llamada_2`. Hasta ahí solo convertiste datos. Después corriste dos conversaciones desde el mismo estado inicial, una por decisión.

La columna del medio de la salida muestra un identificador por intento de cancelación. Para leer la tabla, contá los elementos de la lista. Con `[]` hubo cero intentos y con `['A-1002']` hubo uno. Dos apariciones del mismo pedido contarían como dos intentos.

| Decisión | Pausas | Intentos de cancelar | Estado |
|---|---|---|---|
| Rechazar | 1 | 0 | En preparación |
| Aprobar | 1 | 1 | Cancelado |

# Dónde se toma cada decisión

En este agente, `HumanInTheLoopMiddleware` deja pasar la consulta e interrumpe la cancelación. El agente conserva el estado en memoria. Al retomar el mismo hilo, el programa entrega la decisión correspondiente a la interrupción. La lista de booleanos simula lo que la persona elegiría.

Con aprobación, la tienda todavía verifica que el pedido siga en preparación. Si ya salió, registra el intento y rechaza el cambio. Con rechazo, la función de cancelar ni siquiera corre. Mirar solo el estado final perdería esa diferencia.

La tienda de ejemplo no autentica a Lucía ni comprueba la titularidad. A-1003 pertenece a Tomás. Una confirmación de Lucía no le da permiso sobre ese pedido. En una tienda real, comprobá la identidad y el acceso antes de leer datos o cambiarlos.
