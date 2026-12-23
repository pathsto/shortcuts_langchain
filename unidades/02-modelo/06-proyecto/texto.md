Primer paso del proyecto. Vas a correr el agente sin framework y a cambiarle el guion al fake model. Necesitás Python 3.11 o más nuevo, sin instalar nada más. Las consignas completas están en `proyecto/practicas.md`, unidad 2.

## Corré el caso {ejemplo}

Desde `proyecto/codigo/`:

```sh
python3 sin_framework.py
python3 -m unittest discover -s pruebas
```

Vas a ver dos conversaciones: en la primera se cancela A-1002 y en la segunda no. Las pruebas que necesitan LangChain aparecen como salteadas.

## Cambiá una respuesta

En `guiones.py`, armá un guion nuevo en el que el modelo pide `consultar_pedido` para A-1001, que ya salió, y después contesta sin pedir nada más. Correlo con `conversacion(tu_guion, [])` y anotá cuántas veces se llamó al modelo y si hubo pausa. La lista lleva un `True` o `False` por cada pausa; con la lista vacía, una pausa corta el programa sin cancelar nada.

## Para llevarte {llevarte}

Con un fake model decidís qué responde el modelo. Así probás que tu bucle reacciona bien a cada respuesta.
