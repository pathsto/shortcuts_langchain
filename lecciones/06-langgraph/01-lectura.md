# Un grafo sin modelo

Lucía ya identificó A-1002. Para decidir si hace falta preguntar, alcanza
con leer el pedido. LangGraph coordina ese trabajo sin generar una sola
palabra.

Ejecutá el ejemplo en `proyecto/codigo` con las dependencias de
`requirements.txt`. No necesitás clave de API.

```python
from con_langgraph import armar_grafo
from tienda import Tienda

tienda = Tienda()
grafo = armar_grafo(tienda)
print(type(grafo).__name__)
print(grafo.checkpointer is not None)
print(tienda.registro)
```

## Cómo leer el resultado

Aparecen `CompiledStateGraph` y `True`. Compilar conecta las piezas y
prepara el guardado de estado. Todavía nadie consultó la tienda.

El estado transporta `pedido_id`, `pedido` y `resultado`. El nodo
`consultar` aporta el pedido. Una arista condicional lee ese dato para
elegir el próximo nodo.

`create_agent` también devuelve un grafo compilado. La diferencia está en
quién elige el próximo paso: acá se puede leer la regla sin consultar al
modelo.
