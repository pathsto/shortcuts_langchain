Hay dos problemas distintos que suelen llamarse «memoria»: recordar algo entre conversaciones y evitar que una sola conversación crezca sin control.

# Caso: recortar la conversación de Lucía sin romper los pares

Si un hilo crece mucho, cada vuelta cuesta más y el modelo se distrae. La documentación ofrece recortar o borrar mensajes viejos y `SummarizationMiddleware`, que reemplaza los mensajes antiguos por un resumen. Recortar parece fácil, pero tiene una trampa. Este recorte corre sin instalar nada:

```python
def recortar(mensajes, n):
    """Conserva los últimos n mensajes, sin empezar por un resultado huérfano."""
    corte = max(len(mensajes) - n, 0)
    while corte < len(mensajes) and mensajes[corte]["role"] == "tool":
        corte += 1
    return mensajes[corte:]
```

Aplicado a los 6 mensajes del caso 1 de `sin_framework.py` (`user`, `assistant`, `tool`, `assistant`, `tool`, `assistant`):

| `n` | Corte inicial | Qué queda | Por qué |
|---|---|---|---|
| 3 | Mensaje 4 | `assistant`, `tool`, `assistant` | Empieza en un pedido: el par queda entero |
| 4 | Mensaje 3, un `tool` | Los mismos 3 | Saltea el resultado que perdió su pedido |
| 6 | Mensaje 1 | Los 6 | No recorta nada |

Sin el `while`, con `n=4` el primer mensaje sería un resultado sin su pedido, justo lo que rompe la regla de la unidad 3. Y con cualquier recorte se pierde el pedido original de Lucía: por eso conviene conservar el primer mensaje humano o un resumen.

## Recordar entre conversaciones

La memoria de un hilo termina con el hilo. Para recordar algo entre conversaciones, como que Lucía prefiere retirar en sucursal, LangChain usa un **store**, que se pasa a `create_agent` con `store=` y se organiza por espacios de nombres y claves. Lo que guardes ahí son datos personales: decidí qué entra y por cuánto tiempo. Un resumen pierde detalles, así que no le confíes datos que después tengas que comprobar.

## Para llevarte

La memoria de un hilo se recorta; la que dura entre conversaciones se decide campo por campo. Los datos del negocio viven en el negocio.
