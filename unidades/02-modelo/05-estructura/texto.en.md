---
original: c86126a2a8e6
---
Sometimes you don’t want free text but data with a fixed shape, for example to record what the assistant did.

## A schema for the answer

A LangChain model has `with_structured_output`: you pass it a schema, such as a Pydantic class, a TypedDict or a JSON Schema, and the answer comes back as data with those fields. In an agent, `create_agent` accepts `response_format` for the same purpose.

==A schema turns the answer into data your code can check.==

## In the shop {ejemplo}

When it finishes, the assistant could return:

```python
{"pedido_id": "A-1002", "accion": "cancelado", "confirmado_por_cliente": True}
```

Before showing the message, your code would compare those fields with the shop’s records. That would catch the contradiction in the unit 1 trace, where the model said “cancelled” and the shop had said no.

## Takeaway {llevarte}

Ask for shaped data when your code has to decide something based on the answer.
