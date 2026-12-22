---
original: 0eaba6554402
---
`InMemorySaver` keeps states in the program’s memory. It is perfect for this course and for tests, but it has a clear limit.

## What gets lost

If the process ends, every thread and every pending pause is lost. For production, the human-in-the-loop documentation recommends a persistent checkpointer such as `AsyncPostgresSaver` or `MongoDBSaver`.

==InMemorySaver is for testing; if the process restarts, pending pauses are lost.==

## Why this course doesn’t use a database {ejemplo}

The project has to run without installing services or creating accounts. That is why it uses `InMemorySaver` in the LangChain versions and a dictionary with JSON in the framework-free version. Moving to a real database should only take swapping the checkpointer, but we didn’t test that here.

## Takeaway {llevarte}

Before production, ask how long a pause may last and where it will live in the meantime.
