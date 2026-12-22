# Qué recibió el modelo en cada vuelta

La última respuesta es corta, pero el modelo vio seis mensajes para
escribirla. Recuperá los pasos desde el callback, sin depender del ancho
de la consola.

Ejecutá el ejemplo en `proyecto/codigo` con las dependencias de
`requirements.txt`. No necesitás clave de API.

```python
from runpy import run_path

t = run_path("traza_local.py", run_name="__main__")["traza"]
for r in t.runs.values():
    if r["tipo"] == "modelo":
        print(r["entrada"], r["salida"])
```

## Cómo leer el resultado

`on_chat_model_start` cuenta mensajes y `on_llm_end` guarda nombres de
herramientas o texto. Las entradas son `2 mensajes`, `4 mensajes` y `6
mensajes`.

Al sistema y al pedido se suman primero la propuesta de consulta y su
resultado. Después se suman la solicitud de cancelación y su resultado.
La aprobación permite ejecutar, no agrega otro turno humano al guion.

`on_tool_start` y `on_tool_end` capturan argumentos y resultados. El
tiempo `ms` mide duración, no tokens. Tampoco todos los mensajes miden lo
mismo.
