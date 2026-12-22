A veces no querés texto libre sino datos con forma fija, por ejemplo para registrar qué hizo el asistente.

## Un esquema para la respuesta

Un modelo de LangChain tiene `with_structured_output`: le pasás un esquema, como una clase de Pydantic, un TypedDict o un JSON Schema, y la respuesta llega como datos con esos campos. En un agente, `create_agent` acepta `response_format` para lo mismo.

==Un esquema convierte la respuesta en datos que tu código puede comprobar.==

## En la tienda {ejemplo}

Al terminar, el asistente podría devolver:

```python
{"pedido_id": "A-1002", "accion": "cancelado", "confirmado_por_cliente": True}
```

Antes de mostrar el mensaje, tu código compararía esos campos con el registro de la tienda. Así detectaría la contradicción de la traza de la unidad 1, donde el modelo dijo «cancelado» y la tienda había contestado que no.

## Para llevarte {llevarte}

Pedí datos con forma cuando tu código tenga que decidir algo a partir de la respuesta.
