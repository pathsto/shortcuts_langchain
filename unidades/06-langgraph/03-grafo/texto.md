`con_langgraph.py` escribe la cancelación como un grafo de tres nodos, sin ningún modelo.

## Las piezas {ejemplo}

```python
g = StateGraph(Estado)
g.add_node("consultar", consultar)
g.add_node("confirmar", confirmar)
g.add_node("cancelar", cancelar)
g.add_edge(START, "consultar")
g.add_conditional_edges("consultar", ruta_tras_consultar)
g.add_edge("cancelar", END)
grafo = g.compile(checkpointer=InMemorySaver())
```

`Estado` es un `TypedDict` con `pedido_id`, `pedido` y `resultado`. ==Cada nodo es una función que recibe el estado y devuelve qué cambiar.==

## El camino

`ruta_tras_consultar` lleva a `confirmar` solo si el pedido está en preparación; si no, termina. `confirmar` devuelve `Command(goto="cancelar")` con un «sí» o termina con un «no». La salida del programa muestra los cuatro casos: sí, no, pedido enviado y pedido que sale durante la pausa.

## Para llevarte {llevarte}

En un grafo, el orden de los pasos se lee en el código, no en una traza.
