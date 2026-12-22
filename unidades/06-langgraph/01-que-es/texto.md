Ya usaste LangGraph sin nombrarlo: la pausa de la tienda es una interrupción de LangGraph. Ahora vas a mirarlo de frente.

## Un grafo de estado

LangGraph es un framework de orquestación de bajo nivel y un runtime para agentes con estado. Describís el trabajo como un grafo: un **estado** compartido, **nodos** que son funciones y **aristas** que dicen qué nodo sigue. En el mismo grafo podés mezclar pasos fijos con pasos que decide un modelo.

==LangGraph te deja escribir el orden de los pasos en vez de dejárselo al modelo.==

## Debajo de create_agent {ejemplo}

Según su firma, `create_agent` devuelve un `CompiledStateGraph`, un grafo compilado de LangGraph. Por eso el agente tiene `invoke`, `get_state` y `checkpointer`. LangChain arma ese grafo por vos, con un nodo para el modelo y otro para las herramientas.

## Para llevarte {llevarte}

Cuando un agente de LangChain se te queda corto, el paso siguiente es el grafo que ya tenía adentro.
