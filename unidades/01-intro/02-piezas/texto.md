Un agente tiene tres piezas. Vas a reconocerlas en el caso de la tienda antes de ver código.

## Tres piezas

El **modelo** lee la conversación y responde con texto o con un pedido: «llamá a `consultar_pedido` con A-1002». No ejecuta nada por sí mismo.

Una **herramienta** es una función tuya con nombre, descripción y argumentos. Tu código la ejecuta y le devuelve el resultado al modelo.

El **bucle** repite tres pasos: preguntarle al modelo, ejecutar lo que pidió y sumar el resultado a la conversación. Termina cuando el modelo contesta sin pedir nada. ==El modelo propone; tu código decide qué se ejecuta.==

## La puerta {ejemplo}

En la tienda ficticia, `consultar_pedido` solo lee. `cancelar_pedido` cambia algo que no se deshace fácil. Por eso, cuando el modelo pide cancelar, el bucle se detiene y le pregunta a la persona: «¿Confirmás cancelar A-1002?». Solo con un «sí» se ejecuta.

Esa puerta está en el bucle, no en las instrucciones del modelo. Un modelo puede desobedecer una instrucción, pero no puede saltear código que no le toca correr.

## Para llevarte {llevarte}

Si una acción no tiene vuelta atrás, la confirmación va en el código que ejecuta las herramientas.
