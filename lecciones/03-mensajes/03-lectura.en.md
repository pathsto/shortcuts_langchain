---
original: 99f572d57135
---
A model message can carry more than text: reasoning, citations or tool requests. Each provider returns them in its own format.

# Case: three ways to read the same message

- `content` holds what the provider returned: sometimes a string and sometimes a list of blocks in that provider’s own format.
- `content_blocks`, which LangChain added in version 1.0, gives a list of blocks with standard types, such as `text`, `reasoning` or `tool_call`, the same for every provider.
- `text` returns only the text.

In the project, the model’s second message is built like this:

```python
AIMessage(content="", tool_calls=[ToolCall(name="cancelar_pedido",
          args={"pedido_id": "A-1002"}, id="llamada_2")])
```

`con_langchain.py` prints each message with `m.text`. That is why that line comes out with empty text, and the request is printed separately, by reading `tool_calls`. In `content_blocks`, the same request shows up as a block of type `tool_call`.

## The same idea without installing anything

Imagine a provider that returns `content` as a list. To avoid depending on its format, keep only the text blocks:

```python
def text_only(content):
    if isinstance(content, str):
        return content
    return "".join(b["text"] for b in content if b.get("type") == "text")

raw = [{"type": "thinking", "thinking": "Checking the status..."},
       {"type": "text", "text": "Your order is still being prepared."}]
print(text_only(raw))  # Your order is still being prepared.
print(repr(text_only("")))  # ''
```

`text_only` is a homemade version to understand the idea. In LangChain you don’t write it: `text` and `content_blocks` do that work for every provider they support.

## Takeaway

Read `text` or `content_blocks` if you want your code not to depend on the provider. Read raw `content` only if you need something specific to one.
