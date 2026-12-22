Una herramienta puede fallar de dos maneras muy distintas, y LangChain no las trata igual. `errores_herramienta.py` prueba las dos con LangChain 1.7.1 y sin middleware de errores.

# Caso: dos fallas, dos resultados

El archivo define un `consultar_pedido` que siempre lanza `ConnectionError("la tienda no responde")` y lo hace pedir por un doble del modelo. Con LangChain instalado se corre con `python errores_herramienta.py`. La salida está en `proyecto/evidencia/salida-errores_herramienta.txt`:

```text
1. Argumentos inválidos -> ToolMessage status=error: Error invoking tool 'consultar_pedido' with kwargs {'id': 'A-1002'} with error: ...
2. Falla adentro       -> excepción ConnectionError: la tienda no responde
```

| Falla | Qué pasa | Quién se entera |
|---|---|---|
| El modelo manda `id` en vez de `pedido_id` | La validación de argumentos falla antes de correr la función | El modelo, con un `ToolMessage` de error; puede corregirse en la vuelta siguiente |
| La función lanza `ConnectionError` | La ejecución se corta con la excepción | Tu programa; el modelo nunca se entera |

Hay una tercera situación que no es una falla: `tienda.consultar("A-9999")` devuelve `{"pedido_id": "A-9999", "error": "no existe"}`. Es un resultado normal y le llega al modelo como cualquier otro.

## Elegir qué ve el modelo

Para convertir una excepción en mensaje, la documentación muestra un middleware con `@wrap_tool_call` que la atrapa y devuelve un `ToolMessage`. Un boceto, que no corrimos:

```python
from langchain.agents.middleware import wrap_tool_call
from langchain.messages import ToolMessage

@wrap_tool_call
def tienda_caida(request, handler):
    try:
        return handler(request)
    except ConnectionError:
        return ToolMessage("La tienda no responde. Probá más tarde.",
                           tool_call_id=request.tool_call["id"], status="error")
```

Para reintentar está `ToolRetryMiddleware`. Decidí qué errores ve el modelo y cuáles cortan la ejecución. Si una cancelación falla a medias, cortar y avisar puede ser más seguro que dejar que el modelo improvise.

## Para llevarte

Probá cómo falla cada herramienta antes de que falle con un cliente real.
