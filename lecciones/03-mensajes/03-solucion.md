# Variante

| Entrada | Resultado | Por qué |
|---|---|---|
| a | `"Hola"` | Es texto y se devuelve tal cual |
| b | `""` | No hay bloques, así que no hay texto |
| c | `"Tu pedido salió."` | Se unen los bloques de texto, en orden |
| d | `""` | No hay bloques de texto; el pedido hay que leerlo por otro camino |
| e | `KeyError: 'text'` | El bloque dice ser de texto, pero no trae la clave |

Para e, usá `b.get("text", "")`: un bloque mal formado no debería tirar abajo la lectura. El caso d muestra por qué el proyecto lee los pedidos en `tool_calls` y no en el texto. En `content_blocks`, los pedidos de herramienta aparecen como bloques `tool_call`.

# Transferencia

1. El cuerpo de la parte `text/plain`: la imagen se ignora.
2. Solo el cuerpo de `text/plain`, una vez: la parte `text/html` no cumple la regla, aunque diga lo mismo.
3. `None`: no hay ninguna `text/plain`.
4. `"Hola, ¿cómo estás?"`: se unen en orden.
5. `None`: no hay texto que devolver.

La diferencia con `solo_texto` es una decisión de diseño: allá «no hay texto» se escribe `""`, y acá `None` le avisa a otro paso que tiene que decidir. En los dos casos se elige por el tipo de cada parte y no por su posición, igual que hace `content_blocks`.
