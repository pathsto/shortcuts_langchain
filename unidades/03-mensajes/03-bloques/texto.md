Un mensaje del modelo puede traer más que texto: razonamiento, citas, imágenes o pedidos de herramienta. Cada proveedor los devuelve a su manera.

## Una forma común

`content` guarda lo que devolvió el proveedor: a veces un texto y a veces una lista de bloques con su propio formato. Desde la versión 1.0, LangChain agrega `content_blocks`, una lista de bloques con tipos estándar, como `text`, `reasoning` o `tool_call`, que es igual para todos los proveedores. Para quedarte solo con el texto está la propiedad `text`.

==Leé content_blocks o text si querés que tu código no dependa del proveedor.==

## En el proyecto {ejemplo}

`con_langchain.py` imprime cada mensaje con `m.text`. Por eso las llamadas a herramientas aparecen con texto vacío y sus pedidos se leen aparte, en `tool_calls`.

## Para llevarte {llevarte}

Leé `content` crudo solo si necesitás algo propio de un proveedor.
