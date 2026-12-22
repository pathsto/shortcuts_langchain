# Tres salidas para la misma pregunta

Un resultado vacío no significa que Lucía rechazó la cancelación. Seguí
las aristas desde `START` y buscá dónde se escribe cada resultado.

Ejecutá el ejemplo en `proyecto/codigo` con las dependencias de
`requirements.txt`. No necesitás clave de API.

```python
from con_langgraph import correr

for i, voto in [("A-1001", True),
                ("A-1002", False),
                ("A-1002", True)]:
    preguntas, r, tienda = correr(i, voto)
    print(len(preguntas), r, tienda.registro)
```

## Cómo leer el resultado

A-1001 va de `consultar` a `END`. Cero preguntas y `None`: nadie escribió
`resultado`. Cada llamada a `correr` crea una tienda nueva.

Para A-1002 hay una pregunta. Con `False`, `confirmar` usa `Command` para
guardar `no confirmado` y terminar. Con `True` dirige el flujo a
`cancelar`.

Solo el tercer registro contiene dos operaciones. `StateGraph` combina
las actualizaciones parciales: escribir el pedido no borra su
identificador.
