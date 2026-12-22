# Dos intentos y un solo cambio

Al retomar se repite el nodo que llamó a `interrupt`, no todos sus
predecesores. Simulá a mano el error de cancelar al entrar en ese nodo.

Ejecutá el ejemplo en `proyecto/codigo` con las dependencias de
`requirements.txt`. No necesitás clave de API.

```python
from tienda import Tienda

t = Tienda()
for paso in (1, 2):
    print(paso, t.cancelar("A-1002")["motivo"])
print(t.intentos_de_cancelar())
```

## Cómo leer el resultado

La primera entrada imprime `cancelado ahora`. La segunda imprime `ya
estaba cancelado`. La lista contiene A-1002 dos veces.

Aunque la operación sea idempotente respecto del estado final, el primer
intento ya ocurrió sin permiso. Un rechazo posterior no lo deshace.

El grafo real deja el efecto en otro nodo. Mantené estable el orden de
las pausas y dejá que la interrupción llegue al runtime sin atraparla.
