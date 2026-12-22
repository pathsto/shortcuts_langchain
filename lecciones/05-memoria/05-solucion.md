# Variante

1. Corte inicial en el mensaje 7, un `tool`; saltea hasta el 8. Queda solo la respuesta final, `assistant`.
2. Corte inicial en el mensaje 4, `assistant` (cancelar). Quedan 5: ese pedido, su `tool`, el segundo pedido, su `tool` y la respuesta.
3. `n=0` pone el corte al final: queda una lista vacía.
4. Ninguno. En los tres casos, el modelo ya no sabe qué pidió Lucía.

La función cumple la regla de pares, pero no protege lo importante. Un recorte real conserva el primer mensaje humano o un resumen, y decide por pares completos.

# Transferencia

| Dato | Decisión | Por qué |
|---|---|---|
| a | Store de largo plazo | Es una preferencia que la tienda no guarda y sirve en otras conversaciones |
| b | Ya vive en la tienda | La fuente de verdad es el registro de la tienda; una copia se puede desactualizar |
| c | En ningún lado del agente | Es un dato sensible que el agente no necesita |
| d | Store de largo plazo | Otra preferencia útil, con poco riesgo |
| e | No | Un resumen puede estar viejo o equivocado: A-1001 está enviado. Ese dato se consulta |

El caso e muestra el riesgo de confiar en un resumen: un estado de pedido se vuelve a leer en la tienda, como en la validación al actuar.
