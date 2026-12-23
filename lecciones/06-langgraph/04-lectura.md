# Una pregunta pendiente

Para ver la pausa sin el wrapper `correr` (la función que lo envuelve), invocá el mismo grafo dos
veces. El primer retorno entrega la pregunta, no la respuesta.

Ejecutá el ejemplo en `proyecto/codigo` con las dependencias de
`requirements.txt`. No necesitás clave de API.

```python
from con_langgraph import armar_grafo, Command
from tienda import Tienda

g = armar_grafo(Tienda())
cfg = {"configurable": {"thread_id": "L2"}}
datos = {"pedido_id": "A-1002", "pedido": None, "resultado": None}
p = g.invoke(datos, config=cfg, version="v2")
print(p.interrupts[0].value["pregunta"])
fin = g.invoke(Command(resume=False), config=cfg, version="v2")
print(fin.value["resultado"])
```

## Cómo leer el resultado

`interrupt` entrega un diccionario serializable a JSON. `InMemorySaver`
guarda el avance y `thread_id` identifica el hilo dentro de ese guardado.

Al retomar, `interrupt` devuelve `False`. El nodo escribe `no
confirmado`. No hay que volver a enviar los datos iniciales.

Conservar el nombre del hilo no alcanza si se pierde el guardado en
memoria al cerrar el proceso.
