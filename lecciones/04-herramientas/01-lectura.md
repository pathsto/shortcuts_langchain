Una herramienta empieza como una función común. `@tool` la convierte en algo que el modelo puede pedir.

# Caso: lo que saca @tool de consultar_pedido

Con LangChain instalado, desde `proyecto/codigo/`:

```python
from langchain.tools import tool
from tienda import Tienda

tienda = Tienda()

@tool
def consultar_pedido(pedido_id: str) -> dict:
    """Devuelve el estado de un pedido por su id, por ejemplo A-1002."""
    return tienda.consultar(pedido_id)

print(consultar_pedido.name)         # consultar_pedido
print(consultar_pedido.description)  # Devuelve el estado de un pedido por su id, ...
print(consultar_pedido.args)         # {'pedido_id': {'title': 'Pedido Id', 'type': 'string'}}
print(consultar_pedido.invoke({"pedido_id": "A-1002"})["estado"])  # preparando
```

| De la función | Pasa a ser | Lo ve el modelo |
|---|---|---|
| El nombre `consultar_pedido` | El nombre de la herramienta | Sí |
| El docstring | La descripción | Sí |
| `pedido_id: str` | El esquema de los argumentos | Sí |
| El cuerpo | Lo que se ejecuta | No |

La documentación dice que las anotaciones de tipo son obligatorias, porque definen el esquema. También recomienda nombres en `snake_case`: algunos proveedores rechazan espacios o símbolos.

## Lo que ve el modelo

El modelo solo ve el nombre, la descripción y el esquema; no ve tu código. Si la descripción dice una cosa y la función hace otra, el modelo decide con la descripción. Y todo argumento que aparezca en el esquema es algo que el modelo puede elegir.

La firma también puede tener un parámetro `runtime: ToolRuntime`, que no es un argumento para el modelo. LangChain lo inyecta al ejecutar la herramienta, no lo incluye en el esquema y el modelo no lo ve. Por ahí llegan los datos que pone tu aplicación, como la identidad de la persona.

## Para llevarte

Una herramienta es una promesa escrita en su descripción. Hacé que el código la cumpla, y no le des al modelo argumentos que no debería controlar.
