# La caja salió mientras Lucía decidía

Una autorización no congela el pedido. Compará dos aprobaciones idénticas
cambiando únicamente lo que pasa durante la espera.

Ejecutá el ejemplo en `proyecto/codigo` con las dependencias de
`requirements.txt`. No necesitás clave de API.

```python
from con_langgraph import correr

for cambio in (None, "enviado"):
    q, r, t = correr("A-1002", True, cambio)
    print(len(q), r["ok"], r["motivo"])
    print(t.pedidos["A-1002"]["estado"])
```

## Cómo leer el resultado

En ambos casos hay una pregunta y un intento. Sin cambio, `ok` es
verdadero y el estado final es `cancelado`.

Con envío, `Tienda.cancelar` vuelve a leer `self.pedidos` y devuelve `ya
está enviado`. La copia que se mostró al preguntar ya no describe la
realidad.

Para armar un aviso distinguí el motivo del resultado de la intención de
Lucía. El texto debe describir qué cambió realmente.
