---
original: b4f5f10e73c0
---
`InMemorySaver` keeps states in the program’s memory. It is perfect for this course and for tests, but it has a clear limit.

# Case: the process restarts during the pause

If the process ends, every thread and every pending pause is lost. Lucía may answer “yes” to a question the program has already forgotten. For production, the human-in-the-loop documentation recommends a persistent checkpointer such as `AsyncPostgresSaver` or `MongoDBSaver`.

The no-framework version shows the idea with a file instead of a database:

```python
import json
from pathlib import Path

path = Path("thread-lucia.json")
path.write_text(json.dumps(estado, ensure_ascii=False))  # when pausing

# ... the process ends; hours later another one starts ...
estado = json.loads(path.read_text())  # when resuming
```

## What also needs saving

The agent’s state isn’t the only thing living in memory. `Tienda()` always starts with `PEDIDOS_INICIALES`. If the process restarts, a new shop has A-1002 being prepared again, even if it was cancelled before. In the toy shop it doesn’t matter; in a real one, orders live in the business’s database, not in the agent.

| What is lost on restart | With `InMemorySaver` | With a persistent checkpointer |
|---|---|---|
| The thread’s messages | Yes | No |
| The pending pause | Yes | No |
| The business data | Depends on where it lives, not on the checkpointer | Same |

## Why this course doesn’t use a database

The project has to run without installing services or creating accounts. That is why it uses `InMemorySaver` in the LangChain versions and a dictionary with JSON in the no-framework version. Moving to a real database should only take changing the checkpointer, but we didn’t test that here.

## Takeaway

Before production, ask yourself how long a pause can last and where it will live in the meantime.
