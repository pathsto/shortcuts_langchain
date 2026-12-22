---
original: 09a915f5a6bf
---
# Check your prediction

The script denies cancellation. The response reports A-1002 cancelled
because result and state support it. There is one attempt.

The first result consumes its call. The second raises `LlamadasAmbiguas`.
Counting it twice would invent evidence.

## Applying the rule

Simulate a failed write alongside an optimistic message and check the
visible result. To measure understanding, collect ambiguous requests with
acceptance criteria and evaluate multiple real model responses.
