---
original: 5641957f7b41
---
The model doesn’t receive a loose piece of text but a conversation: a list of messages, each with its role.

## Who says what

- **System** (`SystemMessage`, or `"role": "system"`): the assistant’s instructions.
- **Human** (`HumanMessage`, `"user"`): what Lucía writes.
- **Model** (`AIMessage`, `"assistant"`): text, tool requests or both.
- **Tool** (`ToolMessage`, `"tool"`): the result of running a request.

LangChain accepts objects or dictionaries with `role` and `content`. ==The conversation is an ordered list, and the model rereads all of it on every turn.==

## The case as a list {ejemplo}

At the end of case 1, the list reads: human, model requesting a lookup, tool with “preparando”, model requesting a cancellation, tool with “cancelado ahora” and model with the final reply. `sin_framework.py` builds the same list with dictionaries.

## Takeaway {llevarte}

If you want to know why the model did something, read the list of messages it received.
