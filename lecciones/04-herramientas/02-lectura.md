La descripción de una herramienta es parte de las instrucciones del modelo. Escribila para alguien que no conoce tu tienda.

# Caso: dos descripciones del mismo proyecto

En `con_langchain.py`, `cancelar_pedido` dice: «Cancela un pedido que sigue en preparación.» En la solución de la unidad, `cambiar_direccion` dice:

```text
Cambia la dirección de entrega de un pedido que sigue en preparación.
Usala solo después de consultar el pedido y cuando la persona dio la dirección nueva.
pedido_id: el código, por ejemplo A-1002. direccion: calle, número y localidad.
Devuelve ok y, si no se pudo, el motivo.
```

Comparalas con cuatro preguntas:

| Pregunta | `cancelar_pedido` | `cambiar_direccion` |
|---|---|---|
| ¿Qué hace? | Sí | Sí |
| ¿Cuándo usarla? | No | Sí: después de consultar y con la dirección nueva |
| ¿Qué formato tiene cada argumento? | No | Sí, con ejemplo |
| ¿Qué devuelve? | No | Sí: `ok` y el motivo |

La primera alcanza para este curso porque el modelo es un doble guionado. Con un modelo real, la segunda hace más probable que la use en el momento justo y con el argumento bien escrito. En «Building effective agents», Anthropic sugiere dedicarle a esas definiciones tanto cuidado como al resto de las instrucciones.

## Lo que la descripción no hace

Una buena descripción mejora las decisiones del modelo, pero no reemplaza la validación. Que el pedido siga en preparación lo comprueba `Tienda.cancelar`, no el texto. Si la descripción promete una condición, el código tiene que verificarla igual.

## Para llevarte

Escribí qué hace, cuándo usarla, qué recibe y qué devuelve. Después comprobalo en el código.
