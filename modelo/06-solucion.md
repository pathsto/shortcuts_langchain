A-1001 aparece enviado. Cambió el dato leído y se mantuvo el recorrido de dos turnos, una consulta y cero pausas. La pausa depende de la operación solicitada.

Para A-1002, el primer turno pide la consulta. El segundo se detiene y consume el rechazo. El tercero vuelve a detenerse porque es otra solicitud. Solo entonces se consume la aprobación y se llama a la tienda para cancelar. El cuarto entrega el texto final.

```python
from guiones import INSISTE
from sin_framework import conversacion, FaltaConfirmacion

estado, tienda, modelo = conversacion(INSISTE, [False, True])
assert modelo.llamadas == 4
assert [p[1] for p in estado["traza"] if p[0] == "decision"] == [False, True]
assert sum(p[0] == "pausa" for p in estado["traza"]) == 2
assert tienda.registro == [("consultar", "A-1002"), ("cancelar", "A-1002")]
assert tienda.pedidos["A-1002"]["estado"] == "cancelado"

try:
    conversacion(INSISTE, [False])
except FaltaConfirmacion:
    print("Falta la segunda decisión")
else:
    raise AssertionError
```

Con un solo rechazo queda sin resolver la segunda pausa. La función corta antes de cancelar. Reutilizar el rechazo ocultaría la falta de una decisión. Reutilizar una aprobación en otro caso permitiría actuar dos veces con un solo permiso. El estado final por sí solo tampoco detectaría dos intentos sobre el mismo pedido. Para eso comprobamos el registro completo.

# Comprobá el mismo caso en LangChain

Con las dependencias instaladas, repetí las dos decisiones. El agente devuelve las pausas, el resultado y la tienda. Contá los mensajes de la IA para recuperar la cantidad de turnos. Compará el registro de la tienda con el de la versión en Python puro. Esta vez el componente de confirmación se encarga de las pausas.

```python
from con_langchain import conversacion
from guiones import INSISTE

pausas, resultado, tienda = conversacion(INSISTE, [False, True])
assert len(pausas) == 2
assert sum(m.type == "ai" for m in resultado.value["messages"]) == 4
assert tienda.registro == [("consultar", "A-1002"), ("cancelar", "A-1002")]
assert tienda.pedidos["A-1002"]["estado"] == "cancelado"
```
