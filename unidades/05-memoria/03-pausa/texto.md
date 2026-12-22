Así se ve la pausa de `con_langchain.py`, en modo `per_call`, el que la documentación recomienda para agentes nuevos.

## La pausa {ejemplo}

```python
pausa = agente.invoke(entrada, config=config, version="v2")
for i in pausa.interrupts:
    print(i.id, i.value["name"], i.value["args"])
```

Con `version="v2"`, `invoke` devuelve un objeto con `value`, el estado, e `interrupts`, las pausas pendientes. Cada interrupción trae un `id` y un valor con `type: "tool_approval"`, el nombre y los argumentos de la llamada.

## La respuesta

```python
decision = {pausa.interrupts[0].id: {"type": "approve"}}
agente.invoke(Command(resume=decision), config=config, version="v2")
```

==Retomar es volver a invocar el mismo hilo con la decisión, no seguir una función que quedó esperando.== Entre la pausa y la respuesta, tu programa puede terminar. El estado queda en el checkpointer. Cada pausa lleva su propia decisión: un «sí» no sirve para la siguiente.

## Para llevarte {llevarte}

Una pausa tiene un id. Contestala con ese id, en el mismo hilo.
