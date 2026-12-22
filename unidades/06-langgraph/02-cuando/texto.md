La documentación de LangGraph distingue dos formas de trabajo. En un **flujo**, el orden de los pasos está escrito de antemano. En un **agente**, el modelo decide qué hacer y cuándo terminar.

## Qué gana y qué pierde cada uno

El agente se adapta a pedidos que no previste, pero es menos predecible: puede dar una vuelta de más o saltearse un paso. El flujo hace siempre lo mismo, y por eso es más fácil de probar y de explicar.

==Si sabés el orden de antemano, escribilo; dejá que el modelo decida solo lo que no sabés.==

## La cancelación como flujo {ejemplo}

Para cancelar, el orden se conoce: consultar, comprobar el estado, preguntar y recién entonces cancelar. No hace falta que un modelo lo descubra en cada conversación. Lo que sí es ambiguo es el mensaje de Lucía: puede decir «el del termo» en vez de «A-1002». Ahí un modelo ayuda.

## Para llevarte {llevarte}

Usá el modelo para entender el pedido y el grafo para cumplirlo.
