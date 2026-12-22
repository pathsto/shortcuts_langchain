La pausa del grafo se escribe con una sola función.

## Pausar {ejemplo}

```python
respuesta = interrupt({"pregunta": "¿Confirmás cancelar A-1002?",
                       "pedido": estado["pedido"]})
```

`interrupt()` detiene el grafo y entrega ese valor a quien lo invocó: con `version="v2"`, aparece en `salida.interrupts`. La documentación pide tres cosas: un checkpointer, un `thread_id` y un valor que se pueda convertir a JSON.

## Retomar

```python
grafo.invoke(Command(resume=True), config=config, version="v2")
```

==Lo que pasás en Command(resume=...) es lo que devuelve interrupt() al retomar.== Por eso conviene `True` o `False` y no texto: en Python, `"no"` cuenta como verdadero. El grafo puede esperar indefinidamente: mientras tanto, el estado queda guardado en el checkpointer.

## Para llevarte {llevarte}

`interrupt()` hace una pregunta y `Command(resume=...)` trae la respuesta.
