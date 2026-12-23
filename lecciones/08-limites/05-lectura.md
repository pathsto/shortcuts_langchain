# Una frase convincente puede ser falsa

Forzá una contradicción: el guion termina anunciando éxito, pero Lucía
rechaza. Así podés probar qué respuesta recibe sin confiar en que un
modelo elija equivocarse.

Ejecutá el ejemplo en `proyecto/codigo` con las dependencias de
`requirements.txt`. No necesitás clave de API.

```python
from con_langchain import conversacion, respuesta_final
from guiones import CONSULTA_Y_CANCELA

p, f, t = conversacion(CONSULTA_Y_CANCELA, [False])
print(f.value["messages"][-1].text)
print(respuesta_final(f, t))
print(t.intentos_de_cancelar())
```

## Cómo leer el resultado

El texto del guion dice que se canceló. La respuesta basada en hechos
indica falta de confirmación y pedido en preparación. La lista de
intentos está vacía.

`veracidad.emparejar` vincula resultados con llamadas pendientes por
identificador. `respuesta_segun_hechos` consulta también el estado
actual. No busca palabras clave en la frase.

El fake model prueba cómo maneja tu código una mala decisión. Para medir con
qué frecuencia un modelo entiende «el del termo» harían falta
evaluaciones con ese modelo.
