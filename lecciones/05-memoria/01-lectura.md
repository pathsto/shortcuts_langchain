Para pausar y seguir más tarde, el agente necesita saber dónde quedó. Eso es su estado: lo que sabe de esta conversación en este momento.

# Caso: guardar la pausa como texto y retomarla

En `create_agent`, el estado tiene como mínimo `messages`, la conversación, y con `state_schema` podés sumarle campos propios. Según la documentación, se lee al empezar cada paso y se actualiza al terminarlo. `sin_framework.py` lo arma a mano con un diccionario, y eso permite verlo entero sin instalar nada. Desde `proyecto/codigo/`:

```python
import json
from guiones import CONSULTA_Y_CANCELA, PEDIDO_CLIENTE
from sin_framework import ModeloGuionado, correr, nuevo_estado
from tienda import Tienda

tienda, modelo = Tienda(), ModeloGuionado(CONSULTA_Y_CANCELA)
estado = correr(nuevo_estado(PEDIDO_CLIENTE), modelo, tienda)
print(estado["pendiente"]["nombre"], estado["llamadas_modelo"], len(estado["mensajes"]))
# cancelar_pedido 2 4

guardado = json.dumps(estado, ensure_ascii=False)  # la pausa puede durar horas
estado = correr(json.loads(guardado), modelo, tienda, aprobar=True)
print(estado["fin"], "|", estado["respuesta"])
# respuesta | Cancelé el pedido A-1002.
```

| Campo | Qué guarda en la pausa |
|---|---|
| `mensajes` | Los 4 mensajes hasta el pedido de cancelar |
| `pendiente` | La llamada `llamada_2` que espera confirmación |
| `cola` | Lo que el modelo pidió después en el mismo turno: nada |
| `llamadas_modelo` | 2, para respetar el tope |
| `fin` y `respuesta` | `None`: todavía no terminó |
| `traza` | Los pasos, para leerlos después |

## Por qué todo es texto, números y listas

`json.dumps` solo acepta diccionarios, listas, textos, números, booleanos y `None`. Por eso la traza usa listas y no tuplas, y por eso la tienda no está dentro del estado: es otra cosa, con su propio registro.

## Para llevarte

Si podés guardar el estado y volver a cargarlo, podés pausar el agente en cualquier paso.
