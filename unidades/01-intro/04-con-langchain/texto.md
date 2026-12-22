Ahora, el mismo agente con LangChain 1.7.1 en `con_langchain.py`. Usa las mismas herramientas, el mismo doble guionado y la misma confirmación.

## Lo que resuelve LangChain

`create_agent` arma el bucle. `@tool` saca de tu función el nombre, la descripción y los argumentos. `HumanInTheLoopMiddleware` pausa antes de `cancelar_pedido` y acepta `approve` o `reject`. `InMemorySaver` guarda el estado de cada hilo, y `Command(resume=...)` lo retoma.

```python
HumanInTheLoopMiddleware(interrupt_on={
    "cancelar_pedido": {"allowed_decisions": ["approve", "reject"]},
    "consultar_pedido": False,
}, interrupt_mode="per_call")
```

Para cambiar de proveedor alcanza con cambiar un texto, como `"anthropic:claude-sonnet-5"`.

## Lo que sigue siendo tuyo {ejemplo}

LangChain no decide qué acciones son riesgosas: la lista `interrupt_on` la escribís vos. Tampoco conoce tu negocio: que solo se cancele un pedido en preparación lo controla `Tienda.cancelar`. Y no vuelve bueno a un modelo malo.

En la prueba, las dos versiones produjeron la misma conversación y el mismo resultado. ==LangChain te ahorra plomería, no decisiones.==

## Para llevarte {llevarte}

Usá LangChain para no reescribir el bucle, las pausas y la persistencia. Las reglas de tu negocio siguen en tus herramientas.
