El modelo no recuerda nada entre una llamada y la siguiente. El bucle le vuelve a mandar toda la conversación cada vez.

## Lo que muestra la traza {ejemplo}

`traza_local.py` registra cuántos mensajes recibe el modelo en cada llamada del caso: 2, 4 y 6. Los dos primeros son el mensaje de sistema y el pedido de Lucía. Cada vuelta suma el pedido del modelo y el resultado de la herramienta.

==Cada vuelta del bucle reenvía toda la conversación al modelo.==

## Por qué importa

Más mensajes son más tokens de entrada, y eso cuesta más y tarda más. Según la documentación de memoria, los modelos también responden peor con contextos largos, porque se distraen con lo viejo o lo que no viene al caso. Por eso existen el recorte del historial y `SummarizationMiddleware`, que vas a ver en las unidades 5 y 8.

## Para llevarte {llevarte}

Un agente que da muchas vueltas paga varias veces por el mismo principio de la conversación.
