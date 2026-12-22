# Soluciones razonadas · LangChain con un agente de tienda

Abrí cada solución después de escribir la tuya. Hay más de una respuesta válida en las preguntas de decisión: lo que importa es la justificación.

Los programas de `soluciones/codigo/` se corren desde esa carpeta. Su salida, del 22 de diciembre de 2026, está en `evidencia/salida-solucion-*.txt`.

---

## Unidad 1 · Decidir y leer una traza

**Decisiones.**

- **A. Resumen de reseña → Python sin framework (el SDK del proveedor).** Es una sola llamada, sin herramientas, sin bucle y sin estado. LangChain sería una capa más para depurar.
- **B. Asistente de la tienda → LangChain.** Hay un bucle con dos herramientas, una pausa con confirmación y estado por conversación: justo lo que trae `create_agent` con `HumanInTheLoopMiddleware` y un checkpointer. Python sin framework también es defendible si el equipo prefiere no sumar la dependencia; la unidad 1 muestra que se puede en menos de 200 líneas.
- **C. Reembolso con pasos fijos → LangGraph.** El orden no lo tiene que descubrir un modelo: va escrito en el grafo, con `interrupt()` para la aprobación del supervisor.
- **D. Contar cancelaciones rechazadas → LangSmith**, o registros propios. Es una pregunta sobre trazas de muchas conversaciones, no sobre cómo construir el agente.

**Traza simulada.** Bien: la puerta funcionó (paso 4) y la tienda rechazó cancelar un pedido enviado (paso 6). Mal: la respuesta final (paso 7) contradice el resultado del paso 6, y el modelo ofreció cancelar un pedido enviado (paso 3). Dónde arreglarlo: una prueba o evaluación que compare la respuesta con el resultado de la herramienta; una respuesta con esquema (unidad 2, cápsula 5) para que el código lo compruebe; y, si se quiere, no preguntar cuando el pedido no está en preparación (unidad 6). El proyecto aplica otra defensa: `veracidad.py` no lee el texto del modelo: arma la respuesta a la persona con el historial completo de acciones (cada consulta y cada cancelación, emparejada con su resultado: cada resultado consume su llamada pendiente y no se reutiliza, y un id repetido en un mismo turno corta sin ejecutar nada) y con el estado actual de la tienda. Sin acciones, no presenta nada como hecho.

**Repaso.** Las seis piezas que aparecieron: modelo, herramientas, bucle, confirmación en el código, estado guardado para retomar y tope de llamadas. Si en tu respuesta inicial faltaban las tres últimas, es lo más común: son las que no se ven cuando el ejemplo funciona.

## Unidad 2 · Cambiá el guion

- Sin LangChain instalado: 29 pruebas, 16 pasan y 13 se saltean.
- Guion para A-1001 (`soluciones/codigo/guion_a1001.py`): **no hubo pausa** y se llamó **2 veces** al modelo. El bucle solo se detiene ante `cancelar_pedido`, y este modelo nunca la pidió.
- Ampliación: con A-1003, que ya estaba cancelado, la tienda devuelve `ok: True, motivo: "ya estaba cancelado"` y no cambia nada (idempotencia). El modelo debería decir que el pedido ya estaba cancelado, no que lo canceló ahora.

## Unidad 3 · Leé los mensajes

Caso 2, tal como lo imprimen los programas (`evidencia/salida-sin_framework.txt` y `evidencia/salida-con_langchain.txt`).

`sin_framework.py`, bloque `mensajes`:

```text
     user: 'Hola, ¿dónde está mi pedido A-1002? Si todavía no salió, cancelalo.'
assistant: '' pide [('consultar_pedido', {'pedido_id': 'A-1002'})]
     tool: '{"pedido_id": "A-1002", "cliente": "Lucía", "estado": "preparando", "producto": "Termo 1 L"}'
assistant: '' pide [('cancelar_pedido', {'pedido_id': 'A-1002'})]
     tool: '{"rechazado": true, "motivo": "La persona no confirmó la cancelación."}'
assistant: 'Entendido, no cancelé nada. Tu pedido A-1002 sigue en preparación.'
```

`con_langchain.py`:

```text
human: 'Hola, ¿dónde está mi pedido A-1002? Si todavía no salió, cancelalo.'
   ai: '' pide [('consultar_pedido', {'pedido_id': 'A-1002'})]
 tool: '{"pedido_id": "A-1002", "cliente": "Lucía", "estado": "preparando", "producto": "Termo 1 L"}'
   ai: '' pide [('cancelar_pedido', {'pedido_id': 'A-1002'})]
 tool: 'User rejected the tool call for `cancelar_pedido` with reason: La persona no confirmó la cancelación.'
   ai: 'Entendido, no cancelé nada. Tu pedido A-1002 sigue en preparación.'
```

- Emparejamiento: `user` ↔ `human`, `assistant` ↔ `ai`, `tool` ↔ `tool`. Son seis mensajes en el mismo orden, y cinco tienen el mismo contenido.
- Los pasos `pausa`, `decision` y `respuesta` de la `traza` no tienen mensaje: el modelo nunca los ve. Para él, la conversación pasa directo del pedido de cancelar al resultado, y la `respuesta` para la persona la arma el programa después de su último mensaje.
- El rechazo es el quinto mensaje, y es el único que cambia. Sin framework lo escribe `correr()`: `{"rechazado": true, "motivo": "La persona no confirmó la cancelación."}`. Con LangChain lo escribe `HumanInTheLoopMiddleware`, con `status="error"`, porque la herramienta no se ejecutó: «User rejected the tool call for `cancelar_pedido` with reason: La persona no confirmó la cancelación.»
- Ampliación: en un mensaje con pedido de herramienta, `content_blocks` trae un bloque de tipo `tool_call`. En la respuesta final, uno de tipo `text`.

## Unidad 4 · Una herramienta nueva

Solución completa en `soluciones/codigo/cambiar_direccion.py`.

1. **Sí, va en `interrupt_on`**, con `approve`, `edit` y `reject`. Cambia el pedido, y una dirección equivocada manda el paquete a otro lado. `edit` deja que la persona corrija la dirección antes de aplicarla. `consultar_pedido` sigue sin pausa.
2. Descripción posible: «Cambia la dirección de entrega de un pedido que sigue en preparación. Usala solo después de consultar el pedido y cuando la persona dio la dirección nueva. pedido_id: el código, por ejemplo A-1002. direccion: calle, número y localidad. Devuelve ok y, si no se pudo, el motivo.»
3. Si el pedido ya salió: `ok: False` y el motivo («ya está enviado»), sin tocar nada.

Lo que muestra la corrida: antes de la decisión la dirección no cambió; con `edit` se guardó la dirección corregida («Av. Siempreviva 744») y el modelo recibió una nota que avisa que una persona reemplazó la llamada.

## Unidad 5 · Dos clientes a la vez

**Orden del guion:** Lucía 1 (consultar A-1002), Lucía 2 (cancelar A-1002), Tomás 1 (consultar A-1004), Tomás 2 (cancelar A-1004), Tomás 3 (respuesta sin cancelar), Lucía 3 (respuesta con cancelación).

El checkpointer separa los hilos, pero el doble guionado es un solo iterador: entrega la próxima respuesta a quien le pregunte. Con un modelo real no pasaría, porque cada llamada decide a partir de los mensajes de su hilo.

Solución en `soluciones/codigo/dos_hilos.py`. Resultado: A-1002 cancelado, A-1004 en preparación y seis mensajes en cada hilo.

## Unidad 6 · El pedido cambia en la pausa

1. La línea que evita cancelar está en `Tienda.cancelar`: `if pedido["estado"] != "preparando": return {... "ok": False ...}`. La tienda vuelve a leer el estado al actuar.
2. `efecto_antes_de_interrupt.py`: antes de contestar, el pedido **ya está cancelado**. Con respuesta «no», hay **dos** intentos de cancelar: uno al pausar y otro al retomar, porque el nodo vuelve a correr desde el principio. El segundo devuelve «ya estaba cancelado» gracias a la idempotencia, pero la confirmación ya no sirvió de nada.

Ampliación en `soluciones/codigo/grafo_con_aviso.py`. El nodo `avisar` no tiene efectos: arma el texto a partir de `resultado` y, si no hubo pregunta, del estado del pedido. Así el mensaje nunca contradice lo que pasó.

## Unidad 7 · Leé tu traza

1. Primera invocación: modelo (2 mensajes) → `consultar_pedido` → modelo (4 mensajes), y la pausa. Segunda invocación: `cancelar_pedido` → modelo (6 mensajes). Son dos trazas del mismo hilo.
2. La traza simulada de la unidad 1 tenía pasos «pausa» y «decisión». En la traza de callbacks no aparecen como runs de modelo ni de herramienta: la pausa es el corte entre las dos invocaciones.
3. Ampliación (`soluciones/codigo/traza_rechazo.py`): **no aparece ningún run de `cancelar_pedido`**. La herramienta no se ejecutó; el middleware escribió el mensaje de rechazo sin llamarla. Se ven tres llamadas al modelo y una consulta.

## Unidad 8 · ¿Con o sin LangChain?

Una respuesta posible, entre varias válidas:

- **Con LangChain.** Me ahorra la pausa y la respuesta por id, la persistencia por hilo y el cambio de proveedor. Las pruebas cubren cada versión por separado (29 en total), y las salidas de `evidencia/` muestran la misma secuencia de mensajes en las dos. A mano tendría que mantener el guardado del estado y la reanudación.
- **LangGraph.** Sí para la cancelación: consultar → comprobar → confirmar → cancelar como pasos fijos. El modelo, solo para entender el mensaje de la persona.
- **Topes.** `ModelCallLimitMiddleware(run_limit=6)`: el caso normal usa 3 llamadas y deja margen para una aclaración. `ToolCallLimitMiddleware(tool_name="consultar_pedido", run_limit=3)`. Los dos, porque el de herramienta con `continue` no termina el bucle (unidad 8, cápsula 3).
- **Costo (ficticio).** 1000 × US$ 0,0063 = **US$ 6,30**. Con conversaciones más largas crece más que linealmente por vuelta, porque cada vuelta arrastra el historial.
- **Para producción.** Un modelo real con un juego de evaluaciones; un checkpointer persistente; manejo de errores de herramientas (unidad 4); comprobar que el pedido sea de quien pregunta; y decidir si usar LangSmith, enmascarando datos personales.

La decisión contraria, sin framework, también es válida si se justifica: menos dependencias y control total, a cambio de mantener la persistencia y las pausas.
