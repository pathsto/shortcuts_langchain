`traza_local.py` registra los pasos del agente con un callback de LangChain. Corre en tu máquina, sin cuenta, y no manda nada afuera. Esto es una ejecución real, no una simulación.

## El callback

La clase `TrazaLocal` hereda de `BaseCallbackHandler` y escucha cuatro momentos: `on_chat_model_start`, `on_llm_end`, `on_tool_start` y `on_tool_end`. De cada paso guarda su `run_id`, el de su padre, la entrada, la salida y cuánto tardó. ==Los callbacks de LangChain te muestran cada paso del agente sin mandar nada afuera.==

## La salida {ejemplo}

```text
Primera invocación (termina en la pausa):
   modelo       entrada=2 mensajes  salida=['consultar_pedido']
   herramienta  consultar_pedido    salida={... "estado": "preparando" ...}
   modelo       entrada=4 mensajes  salida=['cancelar_pedido']
Segunda invocación (después de confirmar):
   herramienta  cancelar_pedido     salida={... "cancelado ahora"}
   modelo       entrada=6 mensajes  salida=Tu pedido A-1002 ...
```

## Para llevarte {llevarte}

Antes de pagar por observar, aprendé a leer lo que tu propio código ya puede contarte.
