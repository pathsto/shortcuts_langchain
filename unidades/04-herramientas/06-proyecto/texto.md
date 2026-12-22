Vas a sumar una tercera herramienta al agente de `con_langchain.py`: `cambiar_direccion(pedido_id, direccion)`. Las consignas completas están en `proyecto/practicas.md`, unidad 4.

## Qué tenés que hacer {ejemplo}

1. Agregá a `Tienda` un método que cambie la dirección solo si el pedido sigue en preparación.
2. Definí la herramienta con `@tool`, con una descripción que diga cuándo usarla y qué formato tiene cada argumento.
3. Decidí si va en `interrupt_on` y con qué decisiones: `approve`, `edit`, `reject`.
4. Escribí un guion en el que el modelo pide cambiar la dirección de A-1002, y una prueba que compruebe que nada cambia antes de la confirmación.

## Antes de empezar

Prepará una respuesta para esta pregunta: si el modelo pidiera cambiar la dirección de A-1001, que ya salió, ¿qué debería devolver la herramienta?

## Para llevarte {llevarte}

Cada herramienta nueva trae la misma pregunta: qué cambia, quién confirma y qué pasa si se repite.
