---
original: ba2c70975d01
---
Now the same agent with LangChain 1.7.1, in `con_langchain.py`. It uses the same tools, the same scripted double and the same confirmation.

## What LangChain handles

`create_agent` builds the loop. `@tool` takes the name, description and arguments from your function. `HumanInTheLoopMiddleware` pauses before `cancelar_pedido` and accepts `approve` or `reject`. `InMemorySaver` stores each thread’s state, and `Command(resume=...)` resumes it.

```python
HumanInTheLoopMiddleware(interrupt_on={
    "cancelar_pedido": {"allowed_decisions": ["approve", "reject"]},
    "consultar_pedido": False,
}, interrupt_mode="per_call")
```

Switching provider only takes changing a string, such as `"anthropic:claude-sonnet-5"`.

## What is still yours {ejemplo}

LangChain doesn’t decide which actions are risky: you write the `interrupt_on` list. It doesn’t know your business either: `Tienda.cancelar` is what ensures only orders still being prepared get cancelled. And it won’t turn a weak model into a good one.

In the test, both versions produced the same conversation and the same result. ==LangChain saves you plumbing, not decisions.==

## Takeaway {llevarte}

Use LangChain so you don’t rewrite the loop, the pauses and persistence. Your business rules stay in your tools.
