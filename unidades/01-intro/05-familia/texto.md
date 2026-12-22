Los tres nombres se parecen y suelen aparecer juntos, pero cumplen funciones distintas.

## Tres productos

**LangChain** es el framework: abstracciones para modelos, herramientas y el bucle de agente. Es de código abierto.

**LangGraph** es el runtime de orquestación sobre el que corre LangChain: estado, pausas y ejecución durable. Lo usás directamente cuando querés dibujar el flujo paso a paso. También es de código abierto.

**LangSmith** es una plataforma con cuenta para ver trazas, evaluar y desplegar agentes, hechos con cualquiera de los dos o sin ellos. ==LangChain arma, LangGraph orquesta y LangSmith observa.==

## En la tienda {ejemplo}

El agente de `con_langchain.py` ya corre sobre LangGraph sin que lo veas: sus pausas son interrupciones de LangGraph.

Si quisieras un flujo fijo (consultar, preguntar, cancelar) sin que el modelo elija el orden, lo escribirías como grafo con LangGraph. Para ver cada paso de miles de conversaciones reales usarías LangSmith, que pide una cuenta. Al 22 de diciembre de 2026, su plan Developer es gratis hasta 5000 trazas base por mes.

## Para llevarte {llevarte}

Elegí según lo que necesitás: piezas de agente, control del flujo u observación.
