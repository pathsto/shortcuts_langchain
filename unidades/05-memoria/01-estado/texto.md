Para pausar y seguir más tarde, el agente necesita saber dónde quedó. Eso es su estado.

## Qué guarda

En `create_agent`, el estado tiene como mínimo `messages`, la conversación. Con `state_schema` podés sumarle campos propios. Según la documentación, el estado se lee al empezar cada paso y se actualiza al terminarlo, por ejemplo después de ejecutar una herramienta.

==El estado es lo que el agente sabe de esta conversación en este momento.==

## En la versión sin framework {ejemplo}

`sin_framework.py` lo arma a mano con un diccionario: `mensajes`, `pendiente`, `llamadas_modelo`, `fin` y `traza`. Como todo es texto y números, se guarda con `json.dumps` y se recupera con `json.loads`. Así la pausa sobrevive entre una petición y la siguiente.

## Para llevarte {llevarte}

Si podés guardar el estado y volver a cargarlo, podés pausar el agente en cualquier paso.
