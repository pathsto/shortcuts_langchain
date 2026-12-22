---
original: e42fcfa3eee6
---
To pause and continue later, the agent needs to know where it stopped. That is its state: what it knows about this conversation right now.

# Case: saving the pause as text and resuming it

In `create_agent`, the state has at least `messages`, the conversation, and with `state_schema` you can add your own fields. According to the documentation, it is read at the start of each step and updated at the end. `sin_framework.py` builds it by hand with a dictionary, which lets you see all of it without installing anything. From `proyecto/codigo/`:

```python
import json
from guiones import CONSULTA_Y_CANCELA, PEDIDO_CLIENTE
from sin_framework import ModeloGuionado, correr, nuevo_estado
from tienda import Tienda

tienda, modelo = Tienda(), ModeloGuionado(CONSULTA_Y_CANCELA)
estado = correr(nuevo_estado(PEDIDO_CLIENTE), modelo, tienda)
print(estado["pendiente"]["nombre"], estado["llamadas_modelo"], len(estado["mensajes"]))
# cancelar_pedido 2 4

saved = json.dumps(estado, ensure_ascii=False)  # the pause can last hours
estado = correr(json.loads(saved), modelo, tienda, aprobar=True)
print(estado["fin"], "|", estado["respuesta"])
# respuesta | Cancelé el pedido A-1002.
```

The final reply means “I cancelled order A-1002.”

| Field | What it holds during the pause |
|---|---|
| `mensajes` | The 4 messages up to the cancellation request |
| `pendiente` | The call `llamada_2` waiting for confirmation |
| `cola` | What the model requested afterwards in the same turn: nothing |
| `llamadas_modelo` | 2, to respect the cap |
| `fin` and `respuesta` | `None`: it hasn’t finished yet |
| `traza` | The steps, to read them later |

## Why everything is strings, numbers and lists

`json.dumps` only accepts dictionaries, lists, strings, numbers, booleans and `None`. That is why the trace uses lists and not tuples, and why the shop isn’t inside the state: it is something else, with its own log.

## Takeaway

If you can save the state and load it again, you can pause the agent at any step.
