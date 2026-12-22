---
original: a9a09eac8620
---
The model remembers nothing between one call and the next. The loop sends it the whole conversation again each time.

## What the trace shows {ejemplo}

`traza_local.py` records how many messages the model receives on each call in the case: 2, 4 and 6. The first two are the system message and Lucía’s request. Each turn adds the model’s request and the tool’s result.

==Every turn of the loop resends the whole conversation to the model.==

## Why it matters

More messages mean more input tokens, which cost more and take longer. According to the memory documentation, models also do worse with long contexts, because they get distracted by stale or off-topic content. That is why history trimming and `SummarizationMiddleware` exist, which you will see in units 5 and 8.

## Takeaway {llevarte}

An agent that takes many turns pays several times for the same start of the conversation.
