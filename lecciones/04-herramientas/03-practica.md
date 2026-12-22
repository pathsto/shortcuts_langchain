# Variante

Para cada situación, sin middleware de errores, decidí si el modelo recibe un `ToolMessage` normal, un `ToolMessage` de error o si la ejecución se corta con una excepción.

1. El modelo pide `consultar_pedido` con `{"pedido_id": "A1002"}`, sin guion, y la tienda funciona.
2. El modelo pide `consultar_pedido` con `{"pedido": "A-1002"}`.
3. El modelo pide `consultar_pedido` con `{"pedido_id": "A-1002"}` y la tienda lanza `ConnectionError`.
4. El modelo pide `cancelar_pedido` para A-1001, que ya salió.

# Transferencia

Un agente envía avisos por correo con `enviar_aviso(destino, texto)`. Para cada falla, decidí si conviene que la vea el modelo (para corregirse o avisar a la persona), reintentar o cortar y avisar a una persona del equipo:

| Falla | Descripción |
|---|---|
| a | El modelo pasó `destino="lucia"`, sin dominio |
| b | El servidor de correo no responde |
| c | El servidor aceptó el envío, pero se cortó la conexión antes de confirmar |
| d | El correo rebota porque la casilla no existe |
