En LangChain no guardás el estado a mano. Se lo encargás a un checkpointer, y cada conversación se identifica con un `thread_id`.

# Caso: un agente, dos conversaciones

El **checkpointer** guarda el estado después de cada paso. El **thread_id** dice a qué conversación pertenece:

```python
agente = create_agent(modelo, herramientas, checkpointer=InMemorySaver())
config = {"configurable": {"thread_id": "lucia-1"}}
agente.invoke({"messages": [...]}, config=config)
```

Si volvés a invocar con el mismo `thread_id`, el agente sigue esa conversación. Con otro, empieza de cero. La prueba `test_hilos_separados` invoca el agente en el hilo `a` y después pide el estado del hilo `b` con `agente.get_state(...)`: sus valores están vacíos.

## La idea sin instalar nada

Un checkpointer se comporta como un diccionario de hilo a estado. Esta imitación sirve para razonar:

```python
guardado = {}  # thread_id -> estado

def invocar(hilo, texto):
    estado = guardado.get(hilo, {"mensajes": []})
    estado["mensajes"].append(texto)
    guardado[hilo] = estado
    return len(estado["mensajes"])

print(invocar("lucia", "Hola"))         # 1
print(invocar("lucia", "¿Y A-1002?"))   # 2
print(invocar("tomas", "Hola"))         # 1
```

Lucía y Tomás usan el mismo agente sin verse, porque cada uno tiene su hilo. Sin checkpointer no hay memoria entre invocaciones ni pausas que retomar; la documentación de human-in-the-loop lo pide explícitamente.

## Para llevarte

Un thread_id por conversación, y un checkpointer que lo recuerde.
