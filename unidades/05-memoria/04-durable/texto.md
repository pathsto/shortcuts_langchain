`InMemorySaver` guarda los estados en la memoria del programa. Es perfecto para este curso y para pruebas, pero tiene un límite claro.

## Lo que se pierde

Si el proceso termina, se pierden todos los hilos y todas las pausas pendientes. La documentación de human-in-the-loop recomienda, para producción, un checkpointer persistente como `AsyncPostgresSaver` o `MongoDBSaver`.

==InMemorySaver sirve para probar; si el proceso se reinicia, las pausas pendientes se pierden.==

## Por qué este curso no usa una base {ejemplo}

El proyecto tiene que correr sin instalar servicios ni crear cuentas. Por eso usa `InMemorySaver` en las versiones con LangChain y un diccionario con JSON en la versión sin framework. Para pasar a una base real alcanzaría con cambiar el checkpointer, pero eso no lo probamos acá.

## Para llevarte {llevarte}

Antes de producción, preguntate cuánto puede durar una pausa y dónde va a vivir mientras tanto.
