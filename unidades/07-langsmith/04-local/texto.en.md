---
original: 7d16f6254864
---
`traza_local.py` records the agent’s steps with a LangChain callback. It runs on your machine, without an account, and sends nothing out. This is a real run, not a simulation.

## The callback

The `TrazaLocal` class inherits from `BaseCallbackHandler` and listens to four moments: `on_chat_model_start`, `on_llm_end`, `on_tool_start` and `on_tool_end`. For each step it keeps its `run_id`, its parent’s, the input, the output and how long it took. ==LangChain callbacks show you every step of the agent without sending anything out.==

## The output {ejemplo}

```text
First call (ends at the pause):
   model  input=2 messages  output=['consultar_pedido']
   tool   consultar_pedido  output={... "estado": "preparando" ...}
   model  input=4 messages  output=['cancelar_pedido']
Second call (after confirming):
   tool   cancelar_pedido   output={... "cancelado ahora"}
   model  input=6 messages  output=Tu pedido A-1002 ...
```

## Takeaway {llevarte}

Before paying to observe, learn to read what your own code can already tell you.
