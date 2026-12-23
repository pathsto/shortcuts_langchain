# Un informe que pasa la validación y aun así miente

Querés contar cuántos pedidos canceló el asistente. Buscar «cancelado» en cada respuesta también contaría «el pedido ya estaba cancelado». Además, una frase puede referirse a otro pedido. Separá el identificador, la acción atribuida a esta conversación y la confirmación declarada.

En un modelo compatible podés pedir una salida estructurada con `with_structured_output`. En un agente, `response_format` permite indicar un esquema y leer la salida validada en `structured_response`. Según el modelo y la estrategia, el proveedor puede imponer la estructura o el agente puede obtenerla mediante llamadas a herramientas.

# Probá el límite del esquema

Este ensayo local usa Pydantic, instalado con los paquetes del proyecto. Validamos una respuesta inventada sin pedirle al fake model que genere datos. En el ejemplo, «cancelado» significa que esta operación produjo el cambio.

```python
from typing import Literal
from pydantic import BaseModel, StrictBool
from sin_framework import conversacion
from guiones import CONSULTA_Y_CANCELA

class Informe(BaseModel):
    pedido_id: str
    accion: Literal["cancelado", "sin cambio"]
    confirmado_por_cliente: StrictBool

informe = Informe(pedido_id="A-1002", accion="cancelado",
                  confirmado_por_cliente=True)
id_solicitado = "A-1002"
if informe.pedido_id != id_solicitado:
    print("Pedido incorrecto")
else:
    estado, tienda, modelo = conversacion(CONSULTA_Y_CANCELA, [False])
    decision, = [paso[1] for paso in estado["traza"] if paso[0] == "decision"]
    print(informe.confirmado_por_cliente == decision)
    print(tienda.intentos_de_cancelar())
    print(tienda.pedidos[id_solicitado]["estado"])
```

El identificador solicitado sale del mensaje de Lucía. Fijalo independientemente del informe. Este guion tiene una sola pausa. La coma después de `decision` exige que haya exactamente una decisión en la traza. El registro de la tienda guarda operaciones e identificadores de pedidos, así que por sí solo no dice qué eligió Lucía.

El objeto se construye sin error. Sin embargo, obtenés `False`, `[]` y `preparando`. El campo booleano tiene el tipo correcto pero contradice la decisión. Tampoco hubo intento y el pedido sigue en preparación. Descartá ese informe para el recuento.

Antes de usar el identificador, comprobá que coincida con el pedido solicitado. Para atribuir una cancelación buscá además el resultado de esa operación. Un estado final cancelado por sí solo no te dice quién lo cambió ni cuándo.
