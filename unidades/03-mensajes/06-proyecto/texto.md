Ahora vas a correr la versión con LangChain y a comparar sus mensajes con los de la versión sin framework. La instalación es gratis y no pide cuenta. Si no podés instalar, la salida está en `proyecto/evidencia/`.

## Instalá y corré {ejemplo}

Desde `proyecto/codigo/`, con Python 3.11 o más nuevo:

```sh
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
python con_langchain.py
```

`requirements.txt` fija las versiones 1.7.1 de `langchain`, 1.9.6 de `langchain-core` y 1.3.5 de `langgraph`.

## Compará

Poné lado a lado el bloque `mensajes` de `sin_framework.py` y los mensajes de `con_langchain.py`. Emparejalos por rol: `user` con `human`, `assistant` con `ai` y `tool` con `tool`. Buscá en el caso 2 el mensaje de herramienta que corresponde al rechazo y copiá su texto. Las consignas completas están en `proyecto/practicas.md`, unidad 3.

## Para llevarte {llevarte}

Las dos versiones producen la misma conversación. Cambia quién escribe cada pieza.
