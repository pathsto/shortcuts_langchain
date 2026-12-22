Un mensaje del modelo puede traer más que texto: razonamiento, citas o pedidos de herramienta. Cada proveedor los devuelve con su propio formato.

# Caso: tres formas de leer el mismo mensaje

- `content` guarda lo que devolvió el proveedor: a veces un texto y a veces una lista de bloques con un formato propio de ese proveedor.
- `content_blocks`, que LangChain agregó en la versión 1.0, da una lista de bloques con tipos estándar, como `text`, `reasoning` o `tool_call`, igual para todos los proveedores.
- `text` devuelve solo el texto.

En el proyecto, el segundo mensaje del modelo se arma así:

```python
AIMessage(content="", tool_calls=[ToolCall(name="cancelar_pedido",
          args={"pedido_id": "A-1002"}, id="llamada_2")])
```

`con_langchain.py` imprime cada mensaje con `m.text`. Por eso esa línea sale con texto vacío, y el pedido se imprime aparte, leyendo `tool_calls`. En `content_blocks`, el mismo pedido aparece como un bloque de tipo `tool_call`.

## La misma idea sin instalar nada

Imaginá un proveedor que devuelve `content` como lista. Para no depender de su formato, quedate solo con los bloques de texto:

```python
def solo_texto(content):
    if isinstance(content, str):
        return content
    return "".join(b["text"] for b in content if b.get("type") == "text")

crudo = [{"type": "thinking", "thinking": "Reviso el estado..."},
         {"type": "text", "text": "Tu pedido sigue en preparación."}]
print(solo_texto(crudo))  # Tu pedido sigue en preparación.
print(repr(solo_texto("")))  # ''
```

`solo_texto` es una versión casera para entender la idea. En LangChain no la escribís: `text` y `content_blocks` hacen ese trabajo para cada proveedor que soportan.

## Para llevarte

Leé `text` o `content_blocks` si querés que tu código no dependa del proveedor. Leé `content` crudo solo si necesitás algo propio de uno.
