# Variante

Tomá el guion `CANCELA_DE_UNA` de `guiones.py`: el modelo pide cancelar A-1002 sin consultar y Lucía no confirma (`decisiones=[False]`).

1. Escribí la lista de mensajes que queda en el estado al terminar, con el tipo y un resumen del contenido.
2. Contá cuántos mensajes hay de cada tipo, sin contar el de sistema.
3. ¿Cuántos mensajes recibe el modelo en su segunda llamada, contando el de sistema?

# Transferencia

Un asistente de biblioteca atiende a Sofía. Clasificá cada pieza como `SystemMessage`, `HumanMessage`, `AIMessage` o `ToolMessage`:

| Pieza | Contenido |
|---|---|
| a | «Sos el asistente de la biblioteca. Renová préstamos solo si no hay reservas.» |
| b | «Quiero renovar El túnel.» |
| c | Texto «Reviso tu préstamo» y un pedido `buscar_prestamo` con `libro="El túnel"` |
| d | `{"libro": "El túnel", "reservas": 1}` |
| e | Un resultado con `status="error"`: la bibliotecaria rechazó la renovación |
| f | «No pude renovarlo: hay una reserva.» |

Casos borde: ¿la pieza c es uno o dos mensajes? ¿La pieza e deja de ser un mensaje de herramienta por ser un error?
