## Repaso final

Contestá de memoria y después compará con la idea de cada bloque.

1. **Introducción.** LangChain te da el bucle, las pausas y la persistencia; las reglas del negocio siguen siendo tuyas. LangGraph orquesta y LangSmith observa.
2. **El modelo.** Propone llamadas y no ejecuta nada. Cambiarlo es una línea y una ronda de pruebas. Un fake model prueba tu código, no su criterio.
3. **Mensajes.** El modelo relee toda la lista en cada vuelta. Toda llamada pedida necesita su ToolMessage, también la rechazada.
4. **Herramientas.** El modelo solo ve el nombre, la descripción y el esquema. La que cambia algo valida al actuar y es idempotente.
5. **Estado y memoria.** Checkpointer más `thread_id`. Retomar es volver a invocar el mismo hilo con la decisión.
6. **LangGraph.** Escribí el orden que ya conocés. Al retomar, el nodo vuelve a empezar: los efectos van después del `interrupt()`.
7. **LangSmith.** Registra lo que pasó; pide cuenta. Antes de prenderlo, decidí qué datos personales no deben salir.
8. **Límites y costos.** El costo crece con las vueltas. Poné siempre un tope de llamadas al modelo. Fijá versiones y probá sin gastar.

Ahora sacá el papel del principio. ¿Qué partes nombraste? Las que más se olvidan son la confirmación en el código, el estado para retomar y el tope.

## Apéndice · El código esencial

Para leer sin abrir la carpeta del proyecto. El código completo, con comentarios, está en `{rel}/proyecto/codigo/`.

### El bucle sin framework (`sin_framework.py`)

{codigo:proyecto/codigo/sin_framework.py:procesar_llamadas,correr}

### El mismo agente con LangChain 1.7.1 (`con_langchain.py`)

{codigo:proyecto/codigo/con_langchain.py:armar_agente,decision_para,conversacion}

## Versiones y vigencia

Comprobado el 22 de diciembre de 2026 en PyPI y en docs.langchain.com: langchain 1.7.1 (21 de diciembre de 2026), langchain-core 1.9.6, langgraph 1.3.5 y langsmith 0.18.2. Las pruebas corrieron con advertencias de obsolescencia tratadas como errores y no apareció ninguna. Se evitó lo que la documentación marca como reemplazado u obsoleto: `create_react_agent` (reemplazado por `create_agent` en 1.0), las cadenas de `langchain-classic` y el parámetro `transformers` de `create_agent` (obsoleto desde 1.7). Para las pausas se usa el modo `per_call`, que la documentación recomienda para agentes nuevos.

## Licencia

Material propio bajo CC BY-SA 4.0. La documentación de LangChain citada está en un repositorio con licencia MIT; el artículo de Anthropic y la página de precios no tienen licencia abierta y solo se enlazan.
