---
original: 976d5800f6f6
---
`errores_herramienta.py` tests two different failures with LangChain 1.7.1 and no error middleware. We ran it on 22 December 2026.

## Two failures, two outcomes {ejemplo}

1. **Invalid arguments.** The model sends `id` instead of `pedido_id`. Validation fails and the model receives a `ToolMessage` with `status="error"` explaining what is missing. It can correct itself on the next turn.
2. **Failure inside.** The shop doesn’t respond and the function raises `ConnectionError`. The run stops with that exception and the model never finds out.

## Choosing what the model sees

To turn exceptions into messages, the documentation shows a middleware with `@wrap_tool_call` that catches the error and returns a `ToolMessage`. For retries there is `ToolRetryMiddleware`. ==Decide which errors the model sees and which ones stop the run.== If a cancellation fails halfway, stopping and alerting someone may be safer than letting the model improvise.

## Takeaway {llevarte}

Test how each tool fails before it fails with a real customer.
