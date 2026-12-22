---
original: 6dfeb1d02c67
---
The model remembers nothing between one call and the next. The loop sends it the whole conversation again every time.

# Case: counting what the model receives

`traza_local.py` records how many messages the model receives in each call of case 1. The output is in `proyecto/evidencia/salida-traza_local.txt`:

| Call | Messages received | What was added since the previous one |
|---|---|---|
| 1 | 2 | System and Lucía’s request |
| 2 | 4 | The lookup request and its result |
| 3 | 6 | The cancellation request and its result |

In total, the model read 2 + 4 + 6 = 12 messages to produce 3 replies. The system message and Lucía’s request travelled three times.

## The rule, without installing anything

If each turn requests a single tool, call number n receives 2n messages. With k tool turns and a final reply there are k + 1 calls:

```python
def messages_per_call(rounds):
    return [2 + 2 * i for i in range(rounds + 1)]

print(messages_per_call(2), sum(messages_per_call(2)))  # [2, 4, 6] 12
print(messages_per_call(5), sum(messages_per_call(5)))  # [2, 4, 6, 8, 10, 12] 42
```

The total grows much faster than the conversation: with 5 turns, the last request has 12 messages, but the model read 42.

## Why it matters

More messages mean more input tokens, which costs more and takes longer. According to the memory documentation, models also answer worse with long contexts, because they get distracted by old or irrelevant content. That is why history trimming and `SummarizationMiddleware` exist, which you will see in units 5 and 8.

## Takeaway

Every turn of the loop resends the whole conversation. An agent that takes many turns pays several times for the same beginning.
