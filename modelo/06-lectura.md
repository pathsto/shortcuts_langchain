# Armá una conversación completa con Python

Hasta acá viste una decisión por vez. Ahora vas a cambiar el guion y comprobar el recorrido entero sin instalar paquetes. Desde `proyecto/codigo/`, corré `python3 sin_framework.py` para ver los casos de aprobación y rechazo. En ambos, buscá la secuencia de consulta, pausa, decisión y respuesta.

Para aislar la consulta vamos a quitar la propuesta de cancelación. Cada elemento del guion es una respuesta del modelo. La primera contiene una solicitud. La segunda deja vacía la lista de llamadas para terminar. Si omitís esa segunda respuesta, el bucle vuelve al modelo después de consultar y el iterador se agota.

```python
from sin_framework import conversacion

pedido = "A-1002"
guion = [
    {"texto": "", "llamadas": [
        {"id": "q1", "nombre": "consultar_pedido",
         "args": {"pedido_id": pedido}}
    ]},
    {"texto": "Revisé el pedido.", "llamadas": []},
]
estado, tienda, modelo = conversacion(guion, [], pedido=f"¿Dónde está {pedido}?")
print(modelo.llamadas, tienda.registro)
print([paso[0] for paso in estado["traza"]])
print(estado["respuesta"])
```

Hay dos intervenciones del modelo y una sola consulta. La traza pasa por modelo, herramienta, modelo y respuesta. La tienda informa que el pedido está en preparación. No hizo falta decidir nada porque ninguna solicitud pedía cancelar.

# Dos listas vacías con trabajos distintos

En el último mensaje, `llamadas` vacío significa que el modelo terminó. En `conversacion`, el segundo argumento vacío significa que no aportaste decisiones. Si aparece una pausa, la función lanza `FaltaConfirmacion` antes de ejecutar esa cancelación. Para rechazar explícitamente una sola propuesta usá `[False]`. Eso permite continuar y recibir la respuesta final.

Conservá la traza junto al mensaje para explicar lo que pasó. El fake model sigue su guion aunque el texto del cliente pida otro pedido. Por eso el ejemplo usa la misma variable en el mensaje y en los argumentos.
