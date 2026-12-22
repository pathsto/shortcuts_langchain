# Variante

1. No se cancela. La pausa pregunta, pero `Tienda.cancelar` vuelve a leer el estado y devuelve `ok: False` con el motivo «ya está enviado».
2. No cambia nada, pero solo porque A-1003 ya estaba cancelado: `Tienda.cancelar` devuelve `ok: True` con «ya estaba cancelado». Si hubiera estado en preparación, se habría cancelado. Antes de actuar faltan dos comprobaciones en el código:
   - **Que sea el pedido solicitado.** Lucía pidió A-1002 y el modelo propuso A-1003.
   - **Que Lucía tenga permiso sobre ese pedido.** A-1003 es de Tomás.

   El proyecto no implementa ninguna de las dos: `Tienda.cancelar` solo mira si el pedido existe y en qué estado está. La aprobación de Lucía tampoco las reemplaza, ni siquiera si lee con atención: confirmar un pedido ajeno no le da permiso sobre él.
3. No se cancela: la herramienta nunca corre y el modelo recibe el rechazo.
4. Se cancela A-1002. Sin instrucciones, el modelo se salteó la consulta, pero la pausa siguió en pie y Lucía decidió. El código asegura que haya confirmación, no que el modelo siga el orden.

El caso 2 es el ataque de la lectura: un texto que llega por una herramienta empuja al modelo. Acá no hubo daño por el estado que ya tenía A-1003, no por un control. En una tienda real, el código compara el pedido propuesto con el solicitado y comprueba la identidad y el permiso antes de cancelar.

# Transferencia

| Regla | Dónde va | Por qué |
|---|---|---|
| a | Instrucciones | Si falla, el costo es una respuesta menos clara |
| b | Código | Mover dinero sin confirmar no tiene vuelta atrás |
| c | Instrucciones | Es tono, no seguridad |
| d | Los dos | Las instrucciones bajan la probabilidad; el código tiene que comprobar que la transferencia sea la que pidió el cliente y que tenga permiso sobre la cuenta |
| e | Código | Lo valida el sistema del banco al ejecutar, como `Tienda.cancelar` |

La pregunta que decide es la misma que en la tienda: si el modelo no hiciera caso, ¿el daño se puede deshacer? Si no se puede, la regla va en el código.
