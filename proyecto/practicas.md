# Prácticas · LangChain con un agente de tienda

Una práctica por unidad. Cada una tiene una parte **mínima**, de unos 5 minutos que se suman a los 14 de lectura del bloque, y una **ampliación** optativa. Las ocho mínimas suman unos 40 minutos; con los 112 de lectura, el atajo lleva unas 2 h 30 en total. Escribí tus respuestas antes de abrir [soluciones.md](soluciones.md).

Todo es ficticio: la tienda, Lucía, Tomás y los pedidos. Nada usa red, cuentas, bases de datos ni APIs pagas.

**Qué es simulado y qué es real.** El modelo siempre es un doble guionado: sus respuestas están escritas de antemano en `codigo/guiones.py`. Todo lo demás se ejecuta de verdad: el bucle, las herramientas, la tienda en memoria, el middleware de LangChain, el grafo de LangGraph y los callbacks. Los tokens de `limites.py` son inventados y el precio es ficticio.

**Antes de empezar: nada sale de tu máquina.** Si alguna vez configuraste LangSmith, tu entorno puede tener el trazado prendido. Apagalo en la terminal donde vas a trabajar: `unset LANGSMITH_TRACING_V2 LANGSMITH_TRACING LANGCHAIN_TRACING_V2 LANGCHAIN_TRACING LANGSMITH_API_KEY LANGCHAIN_API_KEY`. Igual, cada programa del proyecto importa primero `sin_trazas.py`, que pone esas cuatro variables de trazado en `false` y apaga LangSmith con `langsmith.configure(enabled=False)`, así que tampoco envía trazas si te olvidás.

**Cómo correr.** Desde `codigo/`:

- Sin instalar nada (Python 3.11 o más nuevo): `python3 sin_framework.py` y `python3 -m unittest discover -s pruebas`.
- Con LangChain (gratis y sin cuenta): `python3 -m venv .venv`, `. .venv/bin/activate`, `pip install -r requirements.txt`. Después, `python con_langchain.py` y el resto.
- Si no podés instalar, la salida de cada programa está en `evidencia/`.

---

## Unidad 1 · Decidir y leer una traza

**Mínima (5 min, sin computadora).**

1. Para cada pedido, elegí Python sin framework, LangChain, LangGraph o LangSmith, y justificá en una línea.
   - A. Un botón que resume la reseña de un producto con una llamada al modelo.
   - B. El asistente de la tienda, con dos herramientas y confirmación antes de cancelar.
   - C. Un reembolso con pasos fijos: verificar, pedir la aprobación de un supervisor y devolver el dinero.
   - D. Saber cuántas conversaciones de la semana terminaron con una cancelación rechazada.
2. Leé la traza simulada de la cápsula 6 y escribí qué salió bien, qué salió mal y dónde lo arreglarías.

**Repaso.** Volvé a la respuesta que guardaste en la cápsula 1 («¿qué partes tendrías que programar?») y marcá cuáles aparecieron en la unidad: modelo, herramientas, bucle, confirmación, estado guardado, tope.

## Unidad 2 · Cambiá el guion

**Mínima (5 min, sin instalar).**

1. Corré `python3 sin_framework.py` y las pruebas. Anotá cuántas pruebas pasan y cuántas se saltean.
2. Escribí un guion nuevo: el modelo pide `consultar_pedido` para A-1001 y después contesta sin pedir nada. Correlo con `conversacion(tu_guion, [])`: la lista lleva un `True` o `False` por cada pausa, y si aparece una pausa sin decisión el programa se corta sin cancelar.
3. Respondé: ¿hubo pausa? ¿Cuántas veces se llamó al modelo?

**Ampliación.** Escribí un guion en el que el modelo pide cancelar A-1003, que ya está cancelado, y Lucía confirma. ¿Qué devuelve la tienda? ¿Qué debería decir el modelo?

## Unidad 3 · Leé los mensajes

**Mínima (5 min, con LangChain instalado o mirando `evidencia/`).**

1. Corré `python3 sin_framework.py` y `python con_langchain.py`. Cada caso de `sin_framework.py` imprime dos bloques: `traza`, los pasos del bucle, y `mensajes`, la lista que recibe el modelo. `con_langchain.py` imprime la pausa, los mensajes, la respuesta a la persona y los intentos de cancelar. Las dos versiones imprimen la `respuesta a la persona` antes de los contadores (llamadas al modelo e intentos de cancelar), y la arman con las acciones y el estado de la tienda, no con el texto del modelo.
2. En el caso 2, poné lado a lado el bloque `mensajes` de `sin_framework.py` y los mensajes de `con_langchain.py`, y emparejá cada uno por rol. ¿Qué pasos de la `traza` no tienen mensaje?
3. Copiá el texto del mensaje de herramienta que corresponde al rechazo en cada versión. ¿Quién lo escribió?

**Ampliación.** En `con_langchain.py`, imprimí `m.content_blocks` de cada mensaje del modelo. ¿Qué tipos de bloque aparecen cuando el mensaje trae un pedido de herramienta?

## Unidad 4 · Una herramienta nueva

**Mínima (5 min).** Respondé por escrito, sin programar todavía:

1. ¿`cambiar_direccion(pedido_id, direccion)` va en `interrupt_on`? ¿Con qué decisiones?
2. Escribí su descripción (docstring).
3. ¿Qué debería devolver si el pedido ya salió?

**Ampliación (15 a 20 min).**

1. Agregá a `Tienda` un método `cambiar_direccion` que vuelva a leer el estado y solo actúe si el pedido sigue en preparación.
2. Definí la herramienta con `@tool` dentro de una copia de `armar_agente`.
3. Escribí un guion en el que el modelo consulta A-1002 y pide cambiar la dirección.
4. Escribí una prueba que compruebe que la dirección no cambia antes de la decisión y que con `edit` se guarda la dirección corregida.

## Unidad 5 · Dos clientes a la vez

**Mínima (5 min).** Escribí en qué orden se van a pedir las respuestas al doble guionado si: Lucía pide cancelar A-1002, Tomás pide cancelar A-1004, los dos quedan en pausa y se retoma primero Tomás (que dice «no») y después Lucía (que dice «sí»).

**Ampliación (15 min).** Programalo con un solo agente y dos `thread_id`. Agregá a la tienda el pedido A-1004 de Tomás, en preparación. Comprobá los estados finales y que cada hilo tenga sus propios mensajes.

## Unidad 6 · El pedido cambia en la pausa

**Mínima (5 min).**

1. Corré `python con_langgraph.py` y encontrá en el código qué línea evita cancelar en el cuarto caso.
2. Abrí `soluciones/codigo/efecto_antes_de_interrupt.py` sin correrlo. Escribí cuántos intentos de cancelar esperás con la respuesta «no» y en qué estado queda el pedido. Después correlo.

**Ampliación (10 min).** Agregá a `con_langgraph.py` un nodo `avisar` que arme el mensaje final para Lucía a partir de `resultado`, también cuando no se preguntó nada porque el pedido ya había salido.

## Unidad 7 · Leé tu traza

**Mínima (5 min).**

1. Corré `python traza_local.py`. Para cada línea, anotá en qué invocación ocurrió y qué mensaje agregó.
2. Compará con la traza simulada de la unidad 1: ¿qué paso de aquella no existe en esta?

**Ampliación (10 min).** Repetí la traza con el guion `CONSULTA_Y_NO_CONFIRMA` y una decisión `reject`. Antes de correrla, escribí qué runs esperás. ¿Aparece un run de `cancelar_pedido`?

## Unidad 8 · ¿Con o sin LangChain?

**Mínima (5 min).** Escribí tu decisión en tres líneas: con o sin LangChain, qué topes y qué falta para producción.

**Ampliación (20 min): informe de una página.**

1. **Con o sin LangChain.** Compará `sin_framework.py` y `con_langchain.py`: qué resolvés a mano en cada uno y qué pruebas pasan los dos.
2. **LangGraph.** ¿Escribirías la cancelación como grafo? ¿Qué parte dejarías al modelo?
3. **Topes.** Elegí `run_limit` para el modelo y para `consultar_pedido`, y justificalos.
4. **Costo.** Con el precio ficticio de `limites.py`, estimá 1000 conversaciones de tres vueltas como las del ejemplo.
5. **Para producción.** Listá lo que falta: modelo real, checkpointer persistente, evaluaciones y si usás LangSmith y con qué datos.
6. **Antes y después.** Compará con tu respuesta de la cápsula 1.
