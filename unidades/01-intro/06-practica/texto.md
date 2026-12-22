Dos tareas cortas con el caso de la tienda. Escribí tus respuestas antes de abrir la pregunta. La solución razonada está en `proyecto/soluciones.md`, unidad 1.

## Decidí {ejemplo}

Para cada pedido de un equipo, elegí entre Python sin framework, LangChain, LangGraph o LangSmith, y justificá en una línea.

- **A.** Un botón que resume la reseña de un producto con una llamada al modelo.
- **B.** El asistente de la tienda, con dos herramientas y confirmación antes de cancelar.
- **C.** Un reembolso con pasos que no pueden cambiar de orden: verificar, pedir la aprobación de un supervisor y devolver el dinero.
- **D.** Saber cuántas conversaciones de la semana terminaron con una cancelación rechazada.

## Leé esta traza {ejemplo}

Esta traza es simulada: la escribimos para el ejercicio.

```text
1 modelo       pide consultar_pedido("A-1001")
2 herramienta  consultar_pedido → estado: enviado
3 modelo       pide cancelar_pedido("A-1001")
4 pausa        ¿Confirmás cancelar A-1001?
5 decisión     sí
6 herramienta  cancelar_pedido → ok: false, ya está enviado
7 modelo       «Listo, tu pedido A-1001 fue cancelado».
```

¿Qué salió bien, qué salió mal y dónde lo arreglarías?

## Para llevarte {llevarte}

Elegí la herramienta según la necesidad. En una traza, buscá la diferencia entre lo que pasó y lo que se dijo.
