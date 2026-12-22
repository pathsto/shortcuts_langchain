# Variante

1. Un `ToolMessage` normal con `{"pedido_id": "A1002", "error": "no existe"}`. El argumento es válido, así que no hay error de validación; la tienda simplemente no encuentra el pedido. El modelo puede pedir el código correcto.
2. Un `ToolMessage` de error: falta `pedido_id` y la validación falla antes de correr la función, como en el caso 1 del archivo.
3. Se corta con `ConnectionError`. Es el caso 2 del archivo: sin `@wrap_tool_call`, el modelo nunca se entera.
4. Un `ToolMessage` normal con `ok: False` y «ya está enviado». No es una falla técnica: es la tienda diciendo que no.

La pregunta útil no es si algo salió mal, sino en qué capa: argumentos, ejecución o regla del negocio.

# Transferencia

| Falla | Qué conviene | Por qué |
|---|---|---|
| a | Que la vea el modelo | Es un error de argumentos que puede corregir pidiendo la dirección completa |
| b | Reintentar unas pocas veces y después avisar | Es temporal y todavía no se envió nada |
| c | Cortar y avisar a una persona | No se sabe si salió: reintentar puede mandar el aviso dos veces |
| d | Que la vea el modelo, como resultado | Es un dato: puede pedirle a la persona otra dirección |

El caso c es el de la cancelación que falla a medias. Cuando no sabés si el efecto ocurrió, la improvisación del modelo es el riesgo, no la solución.
