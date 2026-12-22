# La cancelación que falta en la traza

Comprobá el rechazo con el mismo callback de la aprobación. El guion
propone cancelar, pero el middleware recibe una decisión negativa para
esa llamada.

Ejecutá el ejemplo en `proyecto/codigo` con las dependencias de
`requirements.txt`. No necesitás clave de API.

```python
from traza_local import TrazaLocal, Tienda, armar_agente
from con_langchain import decision_para
from guiones import CONSULTA_Y_NO_CONFIRMA, PEDIDO_CLIENTE
from langchain.messages import HumanMessage
from langgraph.types import Command

t = TrazaLocal()
a = armar_agente(CONSULTA_Y_NO_CONFIRMA, Tienda())
cfg = {"configurable": {"thread_id": "R"}, "callbacks": [t]}
p = a.invoke({"messages": [HumanMessage(PEDIDO_CLIENTE)]},
             config=cfg, version="v2")
d = {p.interrupts[0].id: decision_para(False)}
f = a.invoke(Command(resume=d), config=cfg, version="v2")
t.imprimir()
print([m.status for m in f.value["messages"] if m.type == "tool"])
```

## Cómo leer el resultado

Primero aparecen modelo, consulta y modelo. Al retomar solo aparece el
modelo en la vista filtrada. `decision_para(False)` genera `reject` para
el identificador de la pausa.

Los mensajes de herramienta muestran `success` y `error`. El segundo
comunica el rechazo aunque no exista un run de cancelación.

Compará con `python traza_local.py`: en la aprobación sí aparece la
herramienta antes del último modelo. La pausa se reconoce por
`interrupts`, no por una herramienta de preguntar.
