# Variante

Para cada lista de eventos, predecí qué hace `emparejar`: qué acciones devuelve, en qué orden, o qué error lanza.

| Lista | Eventos |
|---|---|
| A | Llamadas `c1` consultar A-1002 y `c2` consultar A-1001 en el mismo turno; llega el resultado de `c2` y después el de `c1` |
| B | Llamadas `c1` cancelar A-1002 y `c1` consultar A-1002 en el mismo turno |
| C | Llamada `c1` consultar A-1002; su resultado; otro turno con `c1` cancelar A-1002; su resultado |
| D | Llamada `c1` consultar A-1002; llega un resultado con id `c9` |
| E | Llamada `c1` cancelar A-1002 y nada más: la conversación quedó en pausa |

# Transferencia

El guardarropa de un teatro entrega fichas numeradas. Aplicá las mismas reglas a cada situación y decidí si el empleado entrega un abrigo, no entrega nada o tiene que frenar y preguntar:

1. Dos personas dejan abrigos y reciben la misma ficha 14 en la misma noche, mientras el primer abrigo sigue colgado.
2. Alguien presenta la ficha 22, pero nadie dejó nada con ese número.
3. La ficha 14 se devolvió a las 21 y a las 22 se la dan a otra persona.
4. Al cerrar queda un abrigo colgado con la ficha 8. ¿Cuenta como abrigo entregado?
