Una herramienta puede ejecutarse dos veces sin que nadie lo quiera: por un reintento, un doble clic o una forma de retomar que repite el paso.

## Dónde aparece la repetición

La guía de human-in-the-loop advierte que, si mandás varias respuestas juntas y una es inválida, volver a contestar puede ejecutar dos veces las otras herramientas. La de LangGraph explica que, al retomar, el nodo corre de nuevo desde el principio. En la unidad 6 lo vas a ver en acción.

==Una herramienta idempotente se puede repetir sin multiplicar su efecto.==

## En la tienda {ejemplo}

Si `Tienda.cancelar` recibe un pedido ya cancelado, devuelve `ok: True` y el motivo «ya estaba cancelado», sin tocar nada más. Para pagos, la idea es la misma que viste en Fallar bien con las claves de idempotencia de Stripe: identificar la operación para reconocer los reintentos.

## Para llevarte {llevarte}

Diseñá cada herramienta con efectos suponiendo que alguna vez se va a ejecutar dos veces.
