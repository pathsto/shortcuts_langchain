# Una decisión para la tienda

La tienda necesita una cancelación predecible. Antes de elegir tecnología
compará ambas versiones con el mismo rechazo y calculá el costo ficticio
de mil conversaciones.

Ejecutá el ejemplo en `proyecto/codigo` con las dependencias de
`requirements.txt`. No necesitás clave de API.

```python
import sin_framework as sf
import con_langchain as lc
from guiones import CONSULTA_Y_NO_CONFIRMA
from limites import tokens_simulados

g = CONSULTA_Y_NO_CONFIRMA
_, t1, _ = sf.conversacion(g, [False])
_, _, t2 = lc.conversacion(g, [False])
print(t1.registro, t2.registro)
print(round(tokens_simulados()[1] * 1000, 2))
```

## Cómo leer el resultado

Ambas registran solo la consulta. La versión manual administra llamadas
pendientes y reanudación. LangChain aporta el bucle y el middleware, pero
ambas necesitan las reglas de la tienda.

Una decisión posible: interpretar texto libre con un agente y ejecutar la
cancelación identificada con un grafo fijo. Para el agente de consulta,
empezar con tres llamadas al modelo y dos consultas por invocación
permite una segunda búsqueda y una respuesta.

Los US$ 6,30 corresponden al escenario simulado de tres vueltas, no a una
medición del rechazo. Antes de producción faltan persistencia durable,
evaluación real y una política sobre qué trazar.

También faltan dos controles que ninguna versión implementa: que el
pedido propuesto sea el solicitado y que la persona tenga permiso sobre
él. Van en el código, antes de actuar. La confirmación no los reemplaza.
