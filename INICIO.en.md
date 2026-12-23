---
original: a5016eb4a542
---
# LangChain with a shop agent

What does LangChain save you when you build an agent that looks up an order and only cancels after confirmation, and what is still up to you?

Eight units with a free local project. Published. No one has reviewed it in full yet; if you find a mistake, let us know.

Follow Lucía as she tries to cancel an order in a fictional online shop. Unit 1 is a self-contained introduction in cards, about 15 minutes long.

Units 2 through 8 are continuous reading on the site. Each has six lessons with a reading, an exercise, a solution and a question. Predict each outcome, try the exercise and open the solution to check your reasoning. Answer the question from memory before reading the sample answer. We haven’t measured how long they take yet: the 15 minutes cover only the introduction. You can stop between one lesson and the next.

The project runs on your machine for free: the model is a fake model (its answers are already written), so there are no accounts or paid APIs. The framework-free version needs only Python 3.11 or newer; the LangChain versions need `pip install -r requirements.txt`. Versions checked on 22 December 2026: langchain 1.7.1, langchain-core 1.9.6 and langgraph 1.3.5.

## 1. Introduction: LangChain in 15 minutes

1. [What LangChain is and when it helps](./unidades/01-intro/01-que-es/texto.en.md) · [Question](./unidades/01-intro/01-que-es/capsula.en.json)
2. [Model, tool and loop](./unidades/01-intro/02-piezas/texto.en.md) · [Question](./unidades/01-intro/02-piezas/capsula.en.json)
3. [Worked example: the case without a framework](./unidades/01-intro/03-sin-framework/texto.en.md) · [Question](./unidades/01-intro/03-sin-framework/capsula.en.json)
4. [The same case with LangChain](./unidades/01-intro/04-con-langchain/texto.en.md) · [Question](./unidades/01-intro/04-con-langchain/capsula.en.json)
5. [LangChain, LangGraph and LangSmith](./unidades/01-intro/05-familia/texto.en.md) · [Question](./unidades/01-intro/05-familia/capsula.en.json)
6. [Practice · Decide and read a trace](./unidades/01-intro/06-practica/texto.en.md) · [Question](./unidades/01-intro/06-practica/capsula.en.json)

## 2. The model

1. [One interface for many models](./unidades/02-modelo/01-interfaz/texto.en.md) · [Question](./unidades/02-modelo/01-interfaz/capsula.en.json)
2. [Temperature, caps and retries](./unidades/02-modelo/02-parametros/texto.en.md) · [Question](./unidades/02-modelo/02-parametros/capsula.en.json)
3. [The model proposes, it doesn’t run](./unidades/02-modelo/03-propone/texto.en.md) · [Question](./unidades/02-modelo/03-propone/capsula.en.json)
4. [A fake model for free testing](./unidades/02-modelo/04-doble/texto.en.md) · [Question](./unidades/02-modelo/04-doble/capsula.en.json)
5. [Answers with a fixed shape](./unidades/02-modelo/05-estructura/texto.en.md) · [Question](./unidades/02-modelo/05-estructura/capsula.en.json)
6. [Project · Change the script](./unidades/02-modelo/06-proyecto/texto.en.md) · [Question](./unidades/02-modelo/06-proyecto/capsula.en.json)

## 3. Messages

1. [Four message types](./unidades/03-mensajes/01-tipos/texto.en.md) · [Question](./unidades/03-mensajes/01-tipos/capsula.en.json)
2. [Every call gets an answer](./unidades/03-mensajes/02-pares/texto.en.md) · [Question](./unidades/03-mensajes/02-pares/capsula.en.json)
3. [content, text and content_blocks](./unidades/03-mensajes/03-bloques/texto.en.md) · [Question](./unidades/03-mensajes/03-bloques/capsula.en.json)
4. [The system message is not a barrier](./unidades/03-mensajes/04-sistema/texto.en.md) · [Question](./unidades/03-mensajes/04-sistema/capsula.en.json)
5. [History grows on every turn](./unidades/03-mensajes/05-historial/texto.en.md) · [Question](./unidades/03-mensajes/05-historial/capsula.en.json)
6. [Project · Read the messages](./unidades/03-mensajes/06-proyecto/texto.en.md) · [Question](./unidades/03-mensajes/06-proyecto/capsula.en.json)

## 4. Tools

1. [From function to tool](./unidades/04-herramientas/01-tool/texto.en.md) · [Question](./unidades/04-herramientas/01-tool/capsula.en.json)
2. [Describing a tool well](./unidades/04-herramientas/02-descripcion/texto.en.md) · [Question](./unidades/04-herramientas/02-descripcion/capsula.en.json)
3. [When a tool fails](./unidades/04-herramientas/03-errores/texto.en.md) · [Question](./unidades/04-herramientas/03-errores/capsula.en.json)
4. [Reading is not the same as changing](./unidades/04-herramientas/04-efectos/texto.en.md) · [Question](./unidades/04-herramientas/04-efectos/capsula.en.json)
5. [Cancelling twice without breaking anything](./unidades/04-herramientas/05-idempotencia/texto.en.md) · [Question](./unidades/04-herramientas/05-idempotencia/capsula.en.json)
6. [Project · A new tool](./unidades/04-herramientas/06-proyecto/texto.en.md) · [Question](./unidades/04-herramientas/06-proyecto/capsula.en.json)

## 5. State and memory

1. [The agent’s state](./unidades/05-memoria/01-estado/texto.en.md) · [Question](./unidades/05-memoria/01-estado/capsula.en.json)
2. [Checkpointer and thread_id](./unidades/05-memoria/02-hilos/texto.en.md) · [Question](./unidades/05-memoria/02-hilos/capsula.en.json)
3. [Pausing and resuming](./unidades/05-memoria/03-pausa/texto.en.md) · [Question](./unidades/05-memoria/03-pausa/capsula.en.json)
4. [In memory or in a database](./unidades/05-memoria/04-durable/texto.en.md) · [Question](./unidades/05-memoria/04-durable/capsula.en.json)
5. [Long memory and long history](./unidades/05-memoria/05-largo/texto.en.md) · [Question](./unidades/05-memoria/05-largo/capsula.en.json)
6. [Project · Two customers at once](./unidades/05-memoria/06-proyecto/texto.en.md) · [Question](./unidades/05-memoria/06-proyecto/capsula.en.json)

## 6. LangGraph

1. [What LangGraph adds](./unidades/06-langgraph/01-que-es/texto.en.md) · [Question](./unidades/06-langgraph/01-que-es/capsula.en.json)
2. [Agent or workflow](./unidades/06-langgraph/02-cuando/texto.en.md) · [Question](./unidades/06-langgraph/02-cuando/capsula.en.json)
3. [The cancellation graph](./unidades/06-langgraph/03-grafo/texto.en.md) · [Question](./unidades/06-langgraph/03-grafo/capsula.en.json)
4. [interrupt() and Command](./unidades/06-langgraph/04-interrupt/texto.en.md) · [Question](./unidades/06-langgraph/04-interrupt/capsula.en.json)
5. [The node starts over](./unidades/06-langgraph/05-reglas/texto.en.md) · [Question](./unidades/06-langgraph/05-reglas/capsula.en.json)
6. [Project · The order changes during the pause](./unidades/06-langgraph/06-proyecto/texto.en.md) · [Question](./unidades/06-langgraph/06-proyecto/capsula.en.json)

## 7. LangSmith

1. [What LangSmith is](./unidades/07-langsmith/01-que-es/texto.en.md) · [Question](./unidades/07-langsmith/01-que-es/capsula.en.json)
2. [Run, trace, thread and trajectory](./unidades/07-langsmith/02-conceptos/texto.en.md) · [Question](./unidades/07-langsmith/02-conceptos/capsula.en.json)
3. [Turning it on without touching the code](./unidades/07-langsmith/03-activar/texto.en.md) · [Question](./unidades/07-langsmith/03-activar/capsula.en.json)
4. [A home-made trace, no account](./unidades/07-langsmith/04-local/texto.en.md) · [Question](./unidades/07-langsmith/04-local/capsula.en.json)
5. [What shouldn’t go into a trace](./unidades/07-langsmith/05-datos/texto.en.md) · [Question](./unidades/07-langsmith/05-datos/capsula.en.json)
6. [Project · Read your trace](./unidades/07-langsmith/06-proyecto/texto.en.md) · [Question](./unidades/07-langsmith/06-proyecto/capsula.en.json)

## 8. Limits and costs

1. [Where the cost comes from](./unidades/08-limites/01-costo/texto.en.md) · [Question](./unidades/08-limites/01-costo/capsula.en.json)
2. [Measuring tokens](./unidades/08-limites/02-medir/texto.en.md) · [Question](./unidades/08-limites/02-medir/capsula.en.json)
3. [Caps so the loop ends](./unidades/08-limites/03-topes/texto.en.md) · [Question](./unidades/08-limites/03-topes/capsula.en.json)
4. [What LangChain doesn’t give you](./unidades/08-limites/04-no-aporta/texto.en.md) · [Question](./unidades/08-limites/04-no-aporta/capsula.en.json)
5. [Testing for free, and when to pay](./unidades/08-limites/05-probar/texto.en.md) · [Question](./unidades/08-limites/05-probar/capsula.en.json)
6. [Final project · With or without LangChain?](./unidades/08-limites/06-proyecto/texto.en.md) · [Question](./unidades/08-limites/06-proyecto/capsula.en.json)

[Project: practice](proyecto/practicas.en.md) · [Worked solutions](proyecto/soluciones.en.md) · [Code](proyecto/codigo/) · [Sources and links](recursos.json) · [Reading notes](recursos.en.json)
