Así se ve la pausa de `con_langchain.py`, en modo `per_call`, el que la documentación recomienda para agentes nuevos.

# Caso: pausar, guardar y retomar con el id

```python
pausa = agente.invoke(entrada, config=config, version="v2")
for i in pausa.interrupts:
    print(i.id, i.value["name"], i.value["args"])
```

Con `version="v2"`, `invoke` devuelve un objeto con `value`, el estado, e `interrupts`, las pausas pendientes. Cada interrupción trae un `id` y un valor con `type: "tool_approval"`, el nombre y los argumentos de la llamada. Para contestar:

```python
decision = {pausa.interrupts[0].id: {"type": "approve"}}
agente.invoke(Command(resume=decision), config=config, version="v2")
```

Retomar es volver a invocar el mismo hilo con la decisión, no seguir una función que quedó esperando. Entre la pausa y la respuesta tu programa puede terminar: el estado queda en el checkpointer.

## Una decisión por pausa

La función `conversacion` de `con_langchain.py` recibe una lista de decisiones y usa cada una una sola vez:

| Momento | Qué comprueba | Qué pasa si falla |
|---|---|---|
| Antes de empezar | Que cada decisión sea `True` o `False` | `ValueError`, sin tocar la tienda |
| En cada pausa | Que quede una decisión sin usar | `FaltaConfirmacion`, sin retomar |
| Al terminar | Que no sobren decisiones | `ValueError`: «sobran N decisiones» |

Con el guion `CONSULTA_Y_CANCELA` y `[True]` hay una pausa, se usa la única decisión y A-1002 queda cancelado. Un «sí» no sirve para la pausa siguiente: si el modelo vuelve a pedir, hace falta otra decisión.

## Para llevarte

Una pausa tiene un id. Contestala con ese id, en el mismo hilo, y con una decisión propia.
