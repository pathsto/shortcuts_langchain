---
original: a09cfeaf6d9e
---
# Variant

Predict what `text_only` from the reading returns for each `content`:

| Input | `content` |
|---|---|
| a | `"Hello"` |
| b | `[]` |
| c | `[{"type": "text", "text": "Your order "}, {"type": "text", "text": "shipped."}]` |
| d | `[{"type": "tool_use", "name": "consultar_pedido", "input": {"pedido_id": "A-1002"}}]` |
| e | `[{"type": "text"}]` |

Which one makes the function fail? How would you fix it?

If you have LangChain installed, also print `m.content_blocks` for each model message in `con_langchain.py` and write down which block types show up.

# Transfer

A program reads emails. Each email is a list of parts with `type` and `body`. The rule is: return the bodies of the `text/plain` parts joined in order; ignore the rest; if there is no `text/plain` part, return `None` so another step decides.

1. One `text/plain` part and one `image/png`.
2. One `text/plain` and one `text/html` with the same message.
3. Only one `text/html`.
4. Two `text/plain`: “Hi” and “, how are you?”.
5. An empty list.
