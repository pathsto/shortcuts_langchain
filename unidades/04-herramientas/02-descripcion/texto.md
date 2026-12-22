La descripción de una herramienta es parte de las instrucciones del modelo. Escribila para alguien que no conoce tu tienda.

## Dos versiones {ejemplo}

Mala: «Cancela.»

Mejor: «Cancela un pedido que sigue en preparación. Usala solo después de consultar el pedido. pedido_id: el código, por ejemplo A-1002. Devuelve ok y el motivo.»

La segunda dice cuándo usarla, qué formato tiene el argumento y qué esperar como resultado. En «Building effective agents», Anthropic sugiere dedicarle a esas definiciones tanto cuidado como al resto de las instrucciones.

## Lo que la descripción no hace

Una buena descripción hace más probable que el modelo elija bien. ==Describir bien mejora las decisiones del modelo, pero no reemplaza la validación.== Que el pedido siga en preparación lo comprueba `Tienda.cancelar`, no el texto.

## Para llevarte {llevarte}

Escribí qué hace, cuándo usarla y qué recibe. Después comprobalo en el código.
