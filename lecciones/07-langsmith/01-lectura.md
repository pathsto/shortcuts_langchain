# Qué prueba una traza

El modelo pidió cancelar. ¿Llegó el pedido a la tienda? LangSmith es un
servicio con cuenta para observar y evaluar ejecuciones. Para investigar
esta pregunta alcanza el registro local.

Ejecutá el ejemplo en `proyecto/codigo` con las dependencias de
`requirements.txt`. No necesitás clave de API.

```python
from con_langchain import conversacion
from guiones import CONSULTA_Y_CANCELA

p, fin, t = conversacion(CONSULTA_Y_CANCELA, [True])
print(len(p), t.registro)
print(t.pedidos["A-1002"]["estado"])
```

## Cómo leer el resultado

Hay una pausa, una consulta y una cancelación. El estado final es
`cancelado`. El registro solo cuenta operaciones de tienda, no cuántas
veces habló el modelo.

Ejecutá también `python traza_local.py`. El callback muestra la propuesta
antes de la pausa y la ejecución después. El agente usa un guion, no un
proveedor.

Observar explica la secuencia. La confirmación sigue a cargo del
middleware y la regla de estado sigue en la tienda.
