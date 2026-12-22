`InMemorySaver` guarda los estados en la memoria del programa. Es perfecto para este curso y para pruebas, pero tiene un límite claro.

# Caso: el proceso se reinicia durante la pausa

Si el proceso termina, se pierden todos los hilos y todas las pausas pendientes. Lucía puede contestar «sí» a una pregunta que el programa ya olvidó. La documentación de human-in-the-loop recomienda, para producción, un checkpointer persistente como `AsyncPostgresSaver` o `MongoDBSaver`.

La versión sin framework muestra la idea con un archivo en lugar de una base:

```python
import json
from pathlib import Path

ruta = Path("hilo-lucia.json")
ruta.write_text(json.dumps(estado, ensure_ascii=False))  # al pausar

# ... el proceso termina; horas después arranca otro ...
estado = json.loads(ruta.read_text())  # al retomar
```

## Lo que también hay que guardar

El estado del agente no es lo único que vive en memoria. `Tienda()` empieza siempre con `PEDIDOS_INICIALES`. Si el proceso se reinicia, una tienda nueva vuelve a tener A-1002 en preparación, aunque se haya cancelado antes. En la tienda de juguete no importa; en una real, los pedidos viven en la base del negocio, no en el agente.

| Qué se pierde al reiniciar | Con `InMemorySaver` | Con un checkpointer persistente |
|---|---|---|
| Los mensajes del hilo | Sí | No |
| La pausa pendiente | Sí | No |
| Los datos del negocio | Dependen de dónde vivan, no del checkpointer | Igual |

## Por qué este curso no usa una base

El proyecto tiene que correr sin instalar servicios ni crear cuentas. Por eso usa `InMemorySaver` en las versiones con LangChain y un diccionario con JSON en la versión sin framework. Para pasar a una base real alcanzaría con cambiar el checkpointer, pero eso no lo probamos acá.

## Para llevarte

Antes de producción, preguntate cuánto puede durar una pausa y dónde va a vivir mientras tanto.
