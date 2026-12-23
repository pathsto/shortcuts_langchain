# LangChain con un agente de tienda

¿Qué te ahorra LangChain al armar un agente que consulta un pedido y solo cancela con confirmación, y qué sigue siendo tuyo?

Ocho unidades con un proyecto local gratuito. Publicado. Ninguna persona lo revisó completo todavía; si encontrás un error, avisanos.

Seguí a Lucía mientras intenta cancelar un pedido en una tienda ficticia. La unidad 1 es una introducción independiente en tarjetas, de unos 15 minutos.

Las unidades 2 a 8 se leen de corrido en el sitio. Cada una tiene seis lecciones con lectura, práctica, solución y pregunta. Predecí cada resultado, intentá la práctica y abrí la solución para comparar tu razonamiento. Contestá la pregunta de memoria antes de mirar la respuesta modelo. Todavía no medimos cuánto llevan: los 15 minutos son solo de la introducción. Podés cortar entre una lección y otra.

El proyecto corre en tu computadora y gratis: el modelo es un fake model (de mentira, con respuestas ya escritas), así que no hay cuentas ni APIs pagas. La versión sin framework solo pide Python 3.11 o más nuevo; las versiones con LangChain piden `pip install -r requirements.txt`. Versiones comprobadas el 22 de diciembre de 2026: langchain 1.7.1, langchain-core 1.9.6 y langgraph 1.3.5.

## 1. Introducción: LangChain en 15 minutos

1. [¿Qué es LangChain y cuándo conviene?](./unidades/01-intro/01-que-es/texto.md) · [Pregunta](./unidades/01-intro/01-que-es/capsula.json)
2. [Modelo, herramienta y bucle](./unidades/01-intro/02-piezas/texto.md) · [Pregunta](./unidades/01-intro/02-piezas/capsula.json)
3. [Ejemplo trabajado: el caso sin framework](./unidades/01-intro/03-sin-framework/texto.md) · [Pregunta](./unidades/01-intro/03-sin-framework/capsula.json)
4. [El mismo caso con LangChain](./unidades/01-intro/04-con-langchain/texto.md) · [Pregunta](./unidades/01-intro/04-con-langchain/capsula.json)
5. [LangChain, LangGraph y LangSmith](./unidades/01-intro/05-familia/texto.md) · [Pregunta](./unidades/01-intro/05-familia/capsula.json)
6. [Práctica · Decidir y leer una traza](./unidades/01-intro/06-practica/texto.md) · [Pregunta](./unidades/01-intro/06-practica/capsula.json)

## 2. El modelo

1. [Una interfaz para muchos modelos](./unidades/02-modelo/01-interfaz/texto.md) · [Pregunta](./unidades/02-modelo/01-interfaz/capsula.json)
2. [Temperatura, tope y reintentos](./unidades/02-modelo/02-parametros/texto.md) · [Pregunta](./unidades/02-modelo/02-parametros/capsula.json)
3. [El modelo propone, no ejecuta](./unidades/02-modelo/03-propone/texto.md) · [Pregunta](./unidades/02-modelo/03-propone/capsula.json)
4. [Un fake model para probar gratis](./unidades/02-modelo/04-doble/texto.md) · [Pregunta](./unidades/02-modelo/04-doble/capsula.json)
5. [Respuestas con forma fija](./unidades/02-modelo/05-estructura/texto.md) · [Pregunta](./unidades/02-modelo/05-estructura/capsula.json)
6. [Proyecto · Cambiá el guion](./unidades/02-modelo/06-proyecto/texto.md) · [Pregunta](./unidades/02-modelo/06-proyecto/capsula.json)

## 3. Mensajes

1. [Cuatro tipos de mensaje](./unidades/03-mensajes/01-tipos/texto.md) · [Pregunta](./unidades/03-mensajes/01-tipos/capsula.json)
2. [Cada llamada tiene su respuesta](./unidades/03-mensajes/02-pares/texto.md) · [Pregunta](./unidades/03-mensajes/02-pares/capsula.json)
3. [content, text y content_blocks](./unidades/03-mensajes/03-bloques/texto.md) · [Pregunta](./unidades/03-mensajes/03-bloques/capsula.json)
4. [El mensaje de sistema no es una barrera](./unidades/03-mensajes/04-sistema/texto.md) · [Pregunta](./unidades/03-mensajes/04-sistema/capsula.json)
5. [El historial crece en cada vuelta](./unidades/03-mensajes/05-historial/texto.md) · [Pregunta](./unidades/03-mensajes/05-historial/capsula.json)
6. [Proyecto · Leé los mensajes](./unidades/03-mensajes/06-proyecto/texto.md) · [Pregunta](./unidades/03-mensajes/06-proyecto/capsula.json)

## 4. Herramientas

1. [De función a herramienta](./unidades/04-herramientas/01-tool/texto.md) · [Pregunta](./unidades/04-herramientas/01-tool/capsula.json)
2. [Describir bien una herramienta](./unidades/04-herramientas/02-descripcion/texto.md) · [Pregunta](./unidades/04-herramientas/02-descripcion/capsula.json)
3. [Cuando una herramienta falla](./unidades/04-herramientas/03-errores/texto.md) · [Pregunta](./unidades/04-herramientas/03-errores/capsula.json)
4. [Leer no es lo mismo que cambiar](./unidades/04-herramientas/04-efectos/texto.md) · [Pregunta](./unidades/04-herramientas/04-efectos/capsula.json)
5. [Cancelar dos veces sin romper nada](./unidades/04-herramientas/05-idempotencia/texto.md) · [Pregunta](./unidades/04-herramientas/05-idempotencia/capsula.json)
6. [Proyecto · Una herramienta nueva](./unidades/04-herramientas/06-proyecto/texto.md) · [Pregunta](./unidades/04-herramientas/06-proyecto/capsula.json)

## 5. Estado y memoria

1. [El estado del agente](./unidades/05-memoria/01-estado/texto.md) · [Pregunta](./unidades/05-memoria/01-estado/capsula.json)
2. [Checkpointer y thread_id](./unidades/05-memoria/02-hilos/texto.md) · [Pregunta](./unidades/05-memoria/02-hilos/capsula.json)
3. [Pausar y retomar](./unidades/05-memoria/03-pausa/texto.md) · [Pregunta](./unidades/05-memoria/03-pausa/capsula.json)
4. [En memoria o en una base](./unidades/05-memoria/04-durable/texto.md) · [Pregunta](./unidades/05-memoria/04-durable/capsula.json)
5. [Memoria larga y historial largo](./unidades/05-memoria/05-largo/texto.md) · [Pregunta](./unidades/05-memoria/05-largo/capsula.json)
6. [Proyecto · Dos clientes a la vez](./unidades/05-memoria/06-proyecto/texto.md) · [Pregunta](./unidades/05-memoria/06-proyecto/capsula.json)

## 6. LangGraph

1. [Qué agrega LangGraph](./unidades/06-langgraph/01-que-es/texto.md) · [Pregunta](./unidades/06-langgraph/01-que-es/capsula.json)
2. [Agente o flujo](./unidades/06-langgraph/02-cuando/texto.md) · [Pregunta](./unidades/06-langgraph/02-cuando/capsula.json)
3. [El grafo de la cancelación](./unidades/06-langgraph/03-grafo/texto.md) · [Pregunta](./unidades/06-langgraph/03-grafo/capsula.json)
4. [interrupt() y Command](./unidades/06-langgraph/04-interrupt/texto.md) · [Pregunta](./unidades/06-langgraph/04-interrupt/capsula.json)
5. [El nodo vuelve a empezar](./unidades/06-langgraph/05-reglas/texto.md) · [Pregunta](./unidades/06-langgraph/05-reglas/capsula.json)
6. [Proyecto · El pedido cambia en la pausa](./unidades/06-langgraph/06-proyecto/texto.md) · [Pregunta](./unidades/06-langgraph/06-proyecto/capsula.json)

## 7. LangSmith

1. [Qué es LangSmith](./unidades/07-langsmith/01-que-es/texto.md) · [Pregunta](./unidades/07-langsmith/01-que-es/capsula.json)
2. [Run, traza, hilo y trayectoria](./unidades/07-langsmith/02-conceptos/texto.md) · [Pregunta](./unidades/07-langsmith/02-conceptos/capsula.json)
3. [Activarlo sin tocar el código](./unidades/07-langsmith/03-activar/texto.md) · [Pregunta](./unidades/07-langsmith/03-activar/capsula.json)
4. [Una traza casera, sin cuenta](./unidades/07-langsmith/04-local/texto.md) · [Pregunta](./unidades/07-langsmith/04-local/capsula.json)
5. [Lo que no debería ir en una traza](./unidades/07-langsmith/05-datos/texto.md) · [Pregunta](./unidades/07-langsmith/05-datos/capsula.json)
6. [Proyecto · Leé tu traza](./unidades/07-langsmith/06-proyecto/texto.md) · [Pregunta](./unidades/07-langsmith/06-proyecto/capsula.json)

## 8. Límites y costos

1. [De dónde sale el costo](./unidades/08-limites/01-costo/texto.md) · [Pregunta](./unidades/08-limites/01-costo/capsula.json)
2. [Medir tokens](./unidades/08-limites/02-medir/texto.md) · [Pregunta](./unidades/08-limites/02-medir/capsula.json)
3. [Topes para que el bucle termine](./unidades/08-limites/03-topes/texto.md) · [Pregunta](./unidades/08-limites/03-topes/capsula.json)
4. [Lo que LangChain no te da](./unidades/08-limites/04-no-aporta/texto.md) · [Pregunta](./unidades/08-limites/04-no-aporta/capsula.json)
5. [Probar sin gastar, y cuándo gastar](./unidades/08-limites/05-probar/texto.md) · [Pregunta](./unidades/08-limites/05-probar/capsula.json)
6. [Proyecto final · ¿Con o sin LangChain?](./unidades/08-limites/06-proyecto/texto.md) · [Pregunta](./unidades/08-limites/06-proyecto/capsula.json)

[Proyecto: prácticas](proyecto/practicas.md) · [Soluciones razonadas](proyecto/soluciones.md) · [Código](proyecto/codigo/) · [Fuentes y enlaces](recursos.json)
