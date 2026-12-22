---
original: 7f747be460f5
---
# Variant

| List | Result | Why |
|---|---|---|
| A | Two actions: first the lookup of A-1001, then the one of A-1002 | Each result is matched by id, not by position, and actions come out in the order of the results |
| B | `LlamadasAmbiguas`: repeated ids in the same turn, `['c1']` | There is no way to know which of the two a `c1` result answers |
| C | Two actions: the lookup and the cancellation | The first result already consumed `c1`, so the second turn can use it again |
| D | `LlamadasAmbiguas`: result with no pending call, `c9` | Guessing would mean inventing an action |
| E | Empty list | A call with no result isn’t an action: the cancellation didn’t happen |

Case E is the one that matters for the shop: while Lucía hasn’t decided, the history has a cancellation request with no answer, and counting it as done would be lying to her.

# Transfer

1. Stop and ask: it is a repeated id while the first one is still pending (like B).
2. Two answers work: hand over nothing, or stop and ask. It is a result with no pending call (like D). No coat matches that ticket, and `emparejar` also stops instead of guessing.
3. Hand it over, no problem: the ticket was already consumed and can be used again (like C).
4. It doesn’t count: an uncollected coat is a call with no result (like E).

The rule is the same in both worlds: an open ticket identifies a single thing, and a ticket that matches nothing open doesn’t authorise a handover.
