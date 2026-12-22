---
original: 8209e646e8b8
---
Two different problems often get called “memory”.

## Remembering across conversations

A thread’s memory ends with the thread. To remember something across conversations, such as Lucía preferring to collect at a branch, LangChain uses a **store**, passed to `create_agent` with `store=` and organised by namespaces and keys. What you keep there is personal data: decide what goes in and for how long.

## Conversations that get too long {ejemplo}

If a thread grows a lot, every turn costs more and the model gets distracted. The documentation offers trimming or deleting old messages, and `SummarizationMiddleware`, which replaces old messages with a summary. A summary loses detail: don’t trust it with data you will need to check later.

==A thread’s memory gets trimmed; memory that lasts across conversations is decided field by field.==

## Takeaway {llevarte}

Business data lives in the business. The agent’s memory keeps only what nobody else keeps.
