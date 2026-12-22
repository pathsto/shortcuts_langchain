# Variante

| Lista | Resultado | Por qué |
|---|---|---|
| A | Dos acciones: primero la consulta de A-1001 y después la de A-1002 | Cada resultado se une por id, no por posición, y las acciones salen en el orden de los resultados |
| B | `LlamadasAmbiguas`: ids repetidos en un mismo turno, `['c1']` | No hay forma de saber a cuál de los dos responde un resultado `c1` |
| C | Dos acciones: la consulta y la cancelación | El primer resultado ya consumió `c1`, así que el segundo turno puede volver a usarlo |
| D | `LlamadasAmbiguas`: resultado sin llamada pendiente, `c9` | Adivinar sería inventar una acción |
| E | Lista vacía | Una llamada sin resultado no es una acción: la cancelación no ocurrió |

El caso E es el que importa para la tienda: mientras Lucía no decide, el historial tiene un pedido de cancelar sin respuesta, y contarlo como hecho sería mentirle.

# Transferencia

1. Frenar y preguntar: es un id repetido mientras el primero sigue pendiente (como B).
2. Sirven dos respuestas: no entregar nada, o frenar y preguntar. Es un resultado sin llamada pendiente (como D). No hay ningún abrigo que corresponda a esa ficha, y `emparejar` también corta en vez de adivinar.
3. Entregar sin problema: la ficha ya se consumió y puede volver a usarse (como C).
4. No cuenta: un abrigo sin retirar es una llamada sin resultado (como E).

La regla es la misma en los dos mundos: una ficha abierta identifica una sola cosa, y una ficha que no corresponde a nada abierto no autoriza a entregar.
