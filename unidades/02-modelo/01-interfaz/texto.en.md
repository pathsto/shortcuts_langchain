---
original: 4e7cb8ab406f
---
In the shop, the model is the piece that reads Lucía’s request and decides what to do. LangChain wraps it in a shared interface.

## The same methods for all

A chat model takes a list of messages and returns a message. In LangChain, `init_chat_model` creates one from a string in the `provider:model` format, and they all answer to the same methods: `invoke`, `stream` and `batch`.

```python
from langchain.chat_models import init_chat_model
modelo = init_chat_model("anthropic:claude-sonnet-5", temperature=0)
```

Each provider needs its own package, such as `langchain-anthropic`, and a key. ==The shared interface lets you switch provider without rewriting the agent.==

## What doesn’t even out {ejemplo}

The way you call them is the same, but the behaviour isn’t. Given the same request, two models may choose different tools, take different times and cost different amounts. Changing the model string is easy. Knowing whether the new one decides as well means testing it with your cases.

## Takeaway {llevarte}

Switching model costs one line of code and one round of tests.
