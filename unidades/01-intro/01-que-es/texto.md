Caso ficticio. Una tienda en línea quiere un asistente que conteste «¿dónde está mi pedido?» y que pueda cancelar uno, pero solo si la persona lo confirma.

Antes de seguir, anotá tu respuesta: ¿qué partes tendrías que programar para que eso funcione? Guardala. La vas a comparar al final de la unidad.

## Un framework para agentes

LangChain es una biblioteca de código abierto, con licencia MIT, para armar agentes: programas en los que un modelo de lenguaje decide qué herramientas usar para cumplir un pedido. Al 22 de diciembre de 2026, la versión estable es la 1.7.1 y pide Python 3.11 o más nuevo.

Su pieza central es `create_agent`. La documentación lo resume así: ==un agente es un modelo más un harness==, es decir, todo lo que rodea al modelo: instrucciones, herramientas y middleware.

## Cuándo conviene {ejemplo}

Según su documentación, conviene cuando querés armar agentes rápido, con piezas estándar para modelos, herramientas y el bucle, y sin una orquestación compleja.

Para un programa que hace una sola llamada al modelo alcanza con el SDK del proveedor. En «Building effective agents» (2024), Anthropic recomienda empezar llamando a la API directamente y, si usás un framework, entender qué hace por debajo.

## Para llevarte {llevarte}

LangChain te da armados el bucle y las piezas de un agente. Antes de usarlo, nombrá qué partes te ahorraría en tu caso.
