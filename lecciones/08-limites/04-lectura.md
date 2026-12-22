# La regla que no viene en la dependencia

Quitá el agente del experimento. ¿Quién impide cancelar un pedido
enviado? Probá la frontera del negocio directamente con la biblioteca
estándar.

Ejecutá el ejemplo en `proyecto/codigo` con las dependencias de
`requirements.txt`. No necesitás clave de API.

```python
from tienda import Tienda

t = Tienda()
for i in ("A-1001", "A-1002", "A-1002"):
    r = t.cancelar(i)
    print(r["ok"], r["motivo"])
```

## Cómo leer el resultado

El enviado devuelve `False`. Para A-1002 aparecen `True` con `cancelado
ahora` y luego `True` con `ya estaba cancelado`. No intervino ningún
middleware.

La tienda controla las transiciones, pero su método no pide confirmación. El
agente agrega la pausa. Llamar al método directamente omite esa
protección.

A cambio de delegar el bucle hay que mantener versiones.
`requirements.txt` fija LangChain 1.7.1 y LangGraph 1.3.5. Antes de
actualizar, revisá cambios y tratá los avisos de obsolescencia como
errores en las pruebas.
