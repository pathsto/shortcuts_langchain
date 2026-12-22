# Cinco pedidos, dos consultas

El guion `BUCLE` pide una consulta por turno incluso cuando recibe un
error. Compará cuántas propuestas genera con cuántas operaciones registra
la tienda.

Ejecutá el ejemplo en `proyecto/codigo` con las dependencias de
`requirements.txt`. No necesitás clave de API.

```python
from limites import bucle_con_limite, bucle_con_dos_limites

print(bucle_con_limite(3)[:2])
print(bucle_con_dos_limites(2, 5)[:2])
```

## Cómo leer el resultado

Los pares son `(3, 3)` y `(5, 2)`. El primer contador cuenta mensajes del
modelo con llamadas. En este guion cada mensaje de ese tipo pide
exactamente una.

`ToolCallLimitMiddleware` bloquea la tercera consulta y las siguientes.
Su comportamiento `continue` devuelve un error al modelo pero permite
otra vuelta.

`ModelCallLimitMiddleware` usa `run_limit` y `exit_behavior="end"` para
cortar la invocación. El tope no fija cuántos tokens puede traer una
respuesta.
