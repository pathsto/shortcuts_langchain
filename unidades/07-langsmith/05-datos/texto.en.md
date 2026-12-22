---
original: 5f04f175ca83
---
A trace stores the full inputs and outputs of every step. In the shop that includes names, products and, in a real case, addresses.

## The risk {ejemplo}

The output of `traza_local.py` shows `"cliente": "Lucía"` inside the result of `consultar_pedido`. If that trace went to LangSmith, that data would be stored on a third-party service.

==A trace keeps what the agent saw; if it saw personal data, so does the trace.==

## What the documentation offers

LangSmith lets you hide inputs and outputs with `LANGSMITH_HIDE_INPUTS` and `LANGSMITH_HIDE_OUTPUTS`, or mask them with rules and regular expressions through `create_anonymizer`. On the LangChain side, `PIIMiddleware` detects personal data and can mask it before it reaches the model. None of these decides for you what is sensitive in your business.

## Takeaway {llevarte}

List the personal data that passes through the agent before choosing where to keep its traces.
