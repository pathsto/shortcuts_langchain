El modelo no recibe un texto suelto sino una conversación: una lista de mensajes, cada uno con su papel.

## Quién dice qué

- **Sistema** (`SystemMessage`, o `"role": "system"`): las instrucciones del asistente.
- **Humano** (`HumanMessage`, `"user"`): lo que escribe Lucía.
- **Modelo** (`AIMessage`, `"assistant"`): texto, pedidos de herramienta o las dos cosas.
- **Herramienta** (`ToolMessage`, `"tool"`): el resultado de ejecutar un pedido.

LangChain acepta objetos o diccionarios con `role` y `content`. ==La conversación es una lista ordenada, y el modelo la relee entera en cada vuelta.==

## El caso, como lista {ejemplo}

Al terminar el caso 1, la lista queda así: humano, modelo que pide consultar, herramienta con «preparando», modelo que pide cancelar, herramienta con «cancelado ahora» y modelo con la respuesta final. `sin_framework.py` arma la misma lista con diccionarios.

## Para llevarte {llevarte}

Si querés saber por qué el modelo hizo algo, leé la lista de mensajes que recibió.
