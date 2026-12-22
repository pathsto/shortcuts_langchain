En la tienda, el modelo es la pieza que lee el pedido de Lucía y decide qué hacer. LangChain la envuelve en una interfaz común.

## Los mismos métodos para todos

Un modelo de chat recibe una lista de mensajes y devuelve un mensaje. En LangChain, `init_chat_model` crea uno a partir de un texto con el formato `proveedor:modelo`, y todos responden a los mismos métodos: `invoke`, `stream` y `batch`.

```python
from langchain.chat_models import init_chat_model
modelo = init_chat_model("anthropic:claude-sonnet-5", temperature=0)
```

Cada proveedor necesita su paquete, como `langchain-anthropic`, y una clave. ==La interfaz común permite cambiar de proveedor sin reescribir el agente.==

## Lo que no se iguala {ejemplo}

La forma de llamar es la misma, pero el comportamiento no. Ante el mismo pedido, dos modelos pueden elegir herramientas distintas, tardar distinto y costar distinto. Cambiar el texto del modelo es fácil. Saber si el nuevo decide igual de bien exige probarlo con tus casos.

## Para llevarte {llevarte}

Cambiar de modelo cuesta una línea de código y una ronda de pruebas.
