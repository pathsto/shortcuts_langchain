---
original: fad6858653ed
---
There are two different problems that often get called “memory”: remembering something across conversations, and keeping a single conversation from growing out of control.

# Case: trimming Lucía’s conversation without breaking the pairs

If a thread grows a lot, each turn costs more and the model gets distracted. The documentation offers trimming or deleting old messages, and `SummarizationMiddleware`, which replaces old messages with a summary. Trimming looks easy, but it has a trap. This trim runs without installing anything:

```python
def trim(messages, n):
    """Keeps the last n messages, without starting on an orphan result."""
    cut = max(len(messages) - n, 0)
    while cut < len(messages) and messages[cut]["role"] == "tool":
        cut += 1
    return messages[cut:]
```

Applied to the 6 messages of case 1 in `sin_framework.py` (`user`, `assistant`, `tool`, `assistant`, `tool`, `assistant`):

| `n` | Initial cut | What remains | Why |
|---|---|---|---|
| 3 | Message 4 | `assistant`, `tool`, `assistant` | It starts on a request: the pair stays whole |
| 4 | Message 3, a `tool` | The same 3 | It skips the result that lost its request |
| 6 | Message 1 | All 6 | It trims nothing |

Without the `while`, with `n=4` the first message would be a result without its request, exactly what breaks the rule from unit 3. And any trim loses Lucía’s original request: that is why it is worth keeping the first human message or a summary.

## Remembering across conversations

A thread’s memory ends with the thread. To remember something across conversations, like Lucía preferring to pick up at a branch, LangChain uses a **store**, passed to `create_agent` with `store=` and organised by namespaces and keys. What you save there is personal data: decide what goes in and for how long. A summary loses details, so don’t trust it with data you will need to check later.

## Takeaway

A thread’s memory gets trimmed; memory that lasts across conversations is decided field by field. Business data lives in the business.
