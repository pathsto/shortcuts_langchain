# El interruptor que dejó encendido otro proceso

Antes de activar trazas externas, averiguá qué configuración heredó el
proceso. El proyecto hace lo contrario de una activación: fuerza la
captura remota a apagado.

Ejecutá el ejemplo en `proyecto/codigo` con las dependencias de
`requirements.txt`. No necesitás clave de API.

```python
import os
os.environ["LANGSMITH_TRACING"] = "true"
import sin_trazas

for k in sin_trazas.VARIABLES:
    print(k, os.environ[k])
```

## Cómo leer el resultado

En un intérprete nuevo las cuatro líneas terminan en `false`. El ejemplo
modifica solo el entorno del proceso y no invoca al agente.

`sin_trazas` cubre los prefijos `LANGSMITH_` y `LANGCHAIN_`, con
`TRACING` y `TRACING_V2`. Si está instalado LangSmith, limpia la caché de
lectura y llama a `langsmith.configure(enabled=False)`.

En un entorno externo autorizado, `LANGSMITH_API_KEY` autentica y
`LANGSMITH_TRACING` activa el trazado. `LANGSMITH_AGENT_ID` y
`LANGSMITH_AGENT_ENVIRONMENT` identifican agente y entorno. Para
seleccionar invocaciones existe `tracing_context`. Las etiquetas y los
metadatos clasifican, no ocultan.
