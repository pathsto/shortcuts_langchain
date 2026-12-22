---
original: 8b91ef884137
---
LangSmith organises what it records into four levels. You will recognise them in the project’s home-made trace.

## Four words

- **Run**: one step, such as a model call or a tool. It is the equivalent of an OpenTelemetry *span*.
- **Trace**: all the runs of one operation, tied together by a shared identifier.
- **Thread**: the traces of a multi-turn conversation, grouped with a `thread_id` metadata key.
- **Trajectory**: the same conversation flattened into an ordered list of messages.

==A run is a step; a trace, one call; a thread, one conversation.==

## In the shop {ejemplo}

Lucía’s conversation has two calls: the one that ends at the pause and the one that continues after the “yes”. They are two traces in the same thread. `traza_local.py` confirms it: it records two root traces.

## Takeaway {llevarte}

To understand an error, find the trace. To understand a conversation, look at the thread.
