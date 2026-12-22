# Dos raíces para Lucía

Una pausa divide la conversación en dos invocaciones. Para
reconstruirlas, separá los pasos por parentesco antes de contar
conversaciones.

Ejecutá el ejemplo en `proyecto/codigo` con las dependencias de
`requirements.txt`. No necesitás clave de API.

```python
from runpy import run_path

datos = run_path("traza_local.py", run_name="__main__")
t = datos["traza"]
print(sum(r["padre"] is None for r in t.runs.values()))
print(datos["config"]["configurable"]["thread_id"])
```

## Cómo leer el resultado

Las dos últimas líneas son `2` y `hilo-traza`. Cada paso o run tiene un
identificador. Seguí `padre` hasta la raíz para encontrar la traza de esa
invocación.

El hilo agrupa ambas trazas. La trayectoria, en cambio, ordena mensajes:
solicitud humana, propuestas del modelo, respuestas de herramientas y
texto final.

El programa recorta `orden` para imprimir solo la segunda parte al final.
`runs` conserva ambas. No reconstruyas el total desde la última
impresión.
