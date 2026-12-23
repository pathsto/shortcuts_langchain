# LangChain con un agente de tienda

Guía de lectura · Versión 0.1.0 · 22 de diciembre de 2026 · Atajo `langchain`, destino `pathsto/shortcuts_langchain`

Publicado. Ninguna persona lo revisó completo todavía; si encontrás un error, avisanos.

**La pregunta.** ¿Qué te ahorra LangChain al armar un agente que consulta un pedido y solo cancela con confirmación, y qué sigue siendo tuyo?

**Para quién.** Alguien que programa en Python y nunca usó LangChain. Primero los conceptos, después el código.

## Cómo usar esta guía

Esta guía reúne ocho unidades de seis cápsulas breves. La unidad 1 se sostiene sola y lleva unos 15 minutos de lectura. El sitio amplía las unidades 2 a 8 con lecturas de corrido, ejemplos trabajados, prácticas y soluciones. Los minutos que acompañan a cada cápsula son los declarados para el texto breve de esta guía. No incluyen esas lecturas ni sus prácticas, que todavía no tienen un tiempo medido.

| Bloque | Tema | Qué te llevás |
|---|---|---|
| 1 | Introducción | Qué es LangChain, cuándo conviene, el caso sin framework y con LangChain, y la diferencia con LangGraph y LangSmith |
| 2 | El modelo | La interfaz común, los parámetros, el fake model y las respuestas con esquema |
| 3 | Mensajes | Los cuatro tipos, el par llamada-resultado y por qué crece el historial |
| 4 | Herramientas | `@tool`, descripciones, errores, efectos e idempotencia |
| 5 | Estado y memoria | Checkpointer, `thread_id`, pausar y retomar, y memoria larga |
| 6 | LangGraph | Grafos, `interrupt()` y la regla del nodo que vuelve a empezar |
| 7 | LangSmith | Trazas, cómo activarlo y una traza casera sin cuenta |
| 8 | Límites y costos | Tokens, topes, lo que el framework no te da y la decisión final |

En cada cápsula: leé, contestá la pregunta de memoria y recién después abrí la respuesta. Al final de cada bloque está la práctica. Las consignas y las soluciones razonadas están en archivos aparte para que no las veas antes de tiempo.

## Qué es simulado y qué es real

- **Simulado:** el modelo. Es un fake model (`GenericFakeChatModel` en las versiones con LangChain, una clase propia en la versión sin framework) que devuelve respuestas escritas de antemano. Los tokens y el precio de la unidad 8 son inventados. La traza de la práctica de la unidad 1 también está escrita a mano.
- **Real, ejecutado el 22 de diciembre de 2026:** el bucle, las herramientas, la tienda en memoria, `create_agent`, `HumanInTheLoopMiddleware`, `InMemorySaver`, el grafo de LangGraph, los topes y la traza con callbacks. Las salidas están en `{rel}/proyecto/evidencia/`.
- **Descripto, no ejecutado:** conectar un modelo real (pide cuenta y clave de un proveedor) y mandar trazas a LangSmith (pide cuenta). Lo que se dice de eso sale de la documentación oficial, con enlace.

## Requisitos

- Para leer: nada.
- Para la versión sin framework: Python 3.11 o más nuevo, sin instalar nada.
- Para las versiones con LangChain: `pip install -r requirements.txt` dentro de un entorno virtual. Es gratis y no pide cuenta. Versiones fijadas y probadas con Python 3.12.15: langchain 1.7.1, langchain-core 1.9.6 y langgraph 1.3.5.

## Dónde está cada cosa

- Las cápsulas, en formato de atajo: `{rel}/unidades/` (ES y EN).
- El código del proyecto y sus 29 pruebas: `{rel}/proyecto/codigo/`.
- Las prácticas: `{rel}/proyecto/practicas.md`. Las soluciones: `{rel}/proyecto/soluciones.md` y `{rel}/proyecto/soluciones/codigo/`.
- Las fuentes, con licencia y para qué sirve cada una: `{rel}/recursos.json`.

Antes de empezar, escribí en un papel: ¿qué partes tendrías que programar para que un asistente consulte un pedido y solo lo cancele si la persona confirma? Guardalo para el final.
