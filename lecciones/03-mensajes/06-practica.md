# Variante

Sin correr nada, armá la tabla lado a lado para el guion `CANCELA_DE_UNA` con `decisiones=[False]` en las dos versiones.

1. ¿Cuántas filas tiene?
2. Copiá el contenido del mensaje de herramienta en cada versión.
3. ¿Qué pasos de la `traza` de `sin_framework.py` no tienen mensaje?

# Transferencia

Otro sistema guarda sus conversaciones con estos papeles: `instrucciones`, `cliente`, `bot` y `resultado`. Este es un registro:

| Nº | Papel | Contenido |
|---|---|---|
| 1 | `instrucciones` | «Sos el asistente de un gimnasio.» |
| 2 | `cliente` | «Quiero pasar mi clase de las 18 a las 19.» |
| 3 | `bot` | «Lo reviso» y un pedido `mover_clase` con id `m1` |
| 4 | `resultado` | id `m1`: «sin lugar a las 19» |
| 5 | `resultado` | id `m2`: «movida» |
| 6 | `bot` | «Listo, te pasé a las 19.» |

1. Traducí cada papel a una clase de LangChain.
2. ¿Qué fila rompe las reglas de pares?
3. ¿Qué dice la fila 6 que no se puede creer?
