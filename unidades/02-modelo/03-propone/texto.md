Cuando decimos que el modelo «usa» una herramienta, en realidad escribe un pedido. Mirá la forma de ese pedido.

## Una llamada es un dato {ejemplo}

Esto devolvió el doble guionado en la segunda vuelta del caso:

```python
AIMessage(content="", tool_calls=[{"name": "cancelar_pedido",
    "args": {"pedido_id": "A-1002"}, "id": "llamada_2"}])
```

Es un mensaje con un nombre, unos argumentos y un identificador. Todavía no se canceló nada. ==Entre el pedido del modelo y la ejecución está tu código==, y ahí van la confirmación y las validaciones.

## Por qué importa

Un modelo puede pedir una herramienta que no existe, mandar argumentos mal formados o nombrar el pedido de otra persona. Como el pedido es un dato, podés revisarlo antes de ejecutarlo: el nombre, los argumentos y si corresponde hacerlo.

## Para llevarte {llevarte}

Tratá cada llamada que pide el modelo como una solicitud que todavía no se cumplió.
