# Variante

Predecí qué devuelve `solo_texto` de la lectura con cada `content`:

| Entrada | `content` |
|---|---|
| a | `"Hola"` |
| b | `[]` |
| c | `[{"type": "text", "text": "Tu pedido "}, {"type": "text", "text": "salió."}]` |
| d | `[{"type": "tool_use", "name": "consultar_pedido", "input": {"pedido_id": "A-1002"}}]` |
| e | `[{"type": "text"}]` |

¿En cuál falla la función? ¿Cómo la arreglarías?

Si tenés LangChain instalado, imprimí además `m.content_blocks` de cada mensaje del modelo en `con_langchain.py` y anotá qué tipos de bloque aparecen.

# Transferencia

Un programa lee correos. Cada correo es una lista de partes con `tipo` y `cuerpo`. La regla es: devolvé los cuerpos de las partes `text/plain` unidos en orden; ignorá el resto; si no hay ninguna `text/plain`, devolvé `None` para que otro paso decida.

1. Una parte `text/plain` y una `image/png`.
2. Una `text/plain` y una `text/html` con el mismo mensaje.
3. Solo una `text/html`.
4. Dos `text/plain`: «Hola» y «, ¿cómo estás?».
5. Una lista vacía.
