Seguí el pedido de Lucía, una clienta ficticia, paso a paso. Así funciona `sin_framework.py`, el programa del proyecto, que solo usa Python estándar.

## Paso a paso {ejemplo}

1. Lucía escribe: «¿Dónde está mi pedido A-1002? Si todavía no salió, cancelalo».
2. El modelo pide `consultar_pedido("A-1002")`. El bucle la ejecuta y obtiene «preparando».
3. El modelo pide `cancelar_pedido("A-1002")`. El bucle **no** la ejecuta: guarda el estado y devuelve la pregunta.
4. Lucía contesta «sí». El bucle retoma, cancela y le pasa el resultado al modelo.
5. El modelo responde: «Tu pedido quedó cancelado».

## Lo que escribiste vos

En menos de 200 líneas escribiste la lista de mensajes, la traducción de cada pedido a una función, la pausa, el guardado del estado en JSON y un tope de llamadas al modelo.

El modelo de este ejemplo es un ==doble guionado==: devuelve respuestas escritas de antemano. Así el ejemplo es gratis y repetible. No prueba si un modelo real elegiría bien. Prueba que tu bucle hace lo correcto con cada respuesta.

## Para llevarte {llevarte}

Un agente sin framework es un bucle que escribís vos. Lo difícil no es llamar al modelo, sino pausar, guardar y retomar sin ejecutar de más.
