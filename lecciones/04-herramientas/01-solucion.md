# Variante

| Función | Lo que ve el modelo | Problema |
|---|---|---|
| `ver_estado` | Nombre `ver_estado`, descripción «Devuelve el estado de un pedido.», argumento `id_pedido` | Funciona, pero no da un ejemplo del formato, como A-1002 |
| `anular` | Nada: `@tool` lanza `ValueError` al definirla | Sin docstring ni `description`, no hay descripción que mostrar |
| `revisar_pedido` | Nombre y descripción de una consulta inofensiva | El cuerpo cancela: el modelo la va a usar para consultar y va a cancelar pedidos |

`revisar_pedido` es la peor de las tres, porque no falla: hace daño en silencio. El modelo cree en la descripción porque es lo único que ve.

# Transferencia

1. `socio_id`, `libro_id` y `forzar`, este último como booleano opcional.
2. El modelo lo puede poner en `True` cuando alguien insiste, o porque una nota lo empuja, y renovar sobre una reserva ajena. Con `socio_id`, puede poner el número de otra persona y actuar en su nombre.
3. Primero, sacá `forzar`:

```python
@tool
def renovar_prestamo(socio_id: str, libro_id: str) -> dict:
    """Renueva por 14 días un préstamo sin reservas.
    socio_id: el número de socio, por ejemplo S-204. libro_id: el código del libro.
    Devuelve ok y, si no se pudo, el motivo."""
    return renovar(socio_id, libro_id, forzar=False)
```

Falta sacar `socio_id`. Cuando un argumento define identidad o permisos, no puede quedar a elección del modelo: tiene que venir de un contexto confiable, que arma tu aplicación después de autenticar a la persona. Este fragmento sigue la documentación de LangChain y no lo ejecutamos:

```python
from dataclasses import dataclass
from langchain.agents import create_agent
from langchain.tools import tool, ToolRuntime

@dataclass
class Sesion:
    socio_id: str

@tool
def renovar_prestamo(libro_id: str, runtime: ToolRuntime[Sesion]) -> dict:
    """Renueva por 14 días un préstamo sin reservas de quien inició sesión.
    libro_id: el código del libro. Devuelve ok y, si no se pudo, el motivo."""
    return renovar(runtime.context.socio_id, libro_id, forzar=False)

agente = create_agent(modelo, tools=[renovar_prestamo], context_schema=Sesion)
agente.invoke({"messages": mensajes}, context=Sesion(socio_id=socio_autenticado))
```

El modelo solo ve `libro_id`. `ToolRuntime` transporta la identidad, pero no la comprueba: `socio_autenticado` sale del inicio de sesión, nunca del chat. Y `renovar` tiene que comprobar que el préstamo sea de ese socio.

Si alguna vez hace falta forzar, que lo haga una persona por otro camino. Es la misma idea que `cancelar_pedido`: la herramienta solo cancela y la regla de «solo en preparación» no es un argumento.
