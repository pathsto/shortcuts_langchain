Según la documentación vigente, un agente de LangChain manda trazas a LangSmith sin cambios en el código. Esta cápsula describe cómo se hace; el curso no lo ejecuta porque requiere una cuenta.

## Variables de entorno {ejemplo}

```sh
export LANGSMITH_TRACING=true
export LANGSMITH_API_KEY=<tu clave>
export LANGSMITH_AGENT_ID=<id del agente>
export LANGSMITH_AGENT_ENVIRONMENT=local
```

==Con las variables de entorno, cada invocación del agente se registra sin cambiar el código.== Las dos últimas eligen a qué agente y entorno de LangSmith van las trazas.

## Elegir qué se traza

Para trazar solo algunas invocaciones existe `langsmith.tracing_context(enabled=True)`. Y en `config` podés sumar `tags` y `metadata`, como el id de la conversación o el entorno, para filtrar después.

## Para llevarte {llevarte}

Activar LangSmith es una decisión de operación, no de programación. Decidí qué se manda antes de prenderlo.
