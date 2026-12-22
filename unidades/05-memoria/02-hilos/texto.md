En LangChain no guardás el estado a mano. Se lo encargás a un checkpointer.

## Dos piezas

El **checkpointer** guarda el estado después de cada paso. El **thread_id** dice a qué conversación pertenece:

```python
agente = create_agent(modelo, herramientas, checkpointer=InMemorySaver())
config = {"configurable": {"thread_id": "lucia-1"}}
agente.invoke({"messages": [...]}, config=config)
```

Si volvés a invocar con el mismo `thread_id`, el agente sigue esa conversación. Con otro, empieza de cero.

==Sin checkpointer no hay memoria entre invocaciones ni pausas que retomar.== La documentación de human-in-the-loop lo pide explícitamente.

## En el proyecto {ejemplo}

La prueba `test_hilos_separados` invoca el agente en el hilo `a` y después consulta el hilo `b`: su estado está vacío. Lucía y otro cliente pueden usar el mismo agente sin verse.

## Para llevarte {llevarte}

Un thread_id por conversación, y un checkpointer que lo recuerde.
