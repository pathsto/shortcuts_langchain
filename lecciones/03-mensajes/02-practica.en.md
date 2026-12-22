---
original: 567a57c71417
---
# Variant

For each list of events, predict what `emparejar` does: which actions it returns, in what order, or which error it raises.

| List | Events |
|---|---|
| A | Calls `c1` look up A-1002 and `c2` look up A-1001 in the same turn; the result for `c2` arrives, then the one for `c1` |
| B | Calls `c1` cancel A-1002 and `c1` look up A-1002 in the same turn |
| C | Call `c1` look up A-1002; its result; another turn with `c1` cancel A-1002; its result |
| D | Call `c1` look up A-1002; a result arrives with id `c9` |
| E | Call `c1` cancel A-1002 and nothing else: the conversation is paused |

# Transfer

A theatre cloakroom hands out numbered tickets. Apply the same rules to each situation and decide whether the attendant hands over a coat, hands over nothing, or has to stop and ask:

1. Two people leave coats and get the same ticket 14 on the same night, while the first coat is still hanging.
2. Someone shows ticket 22, but nobody left anything with that number.
3. Ticket 14 was returned at 9 pm and at 10 pm it is given to someone else.
4. At closing time a coat with ticket 8 is still hanging. Does it count as a coat handed over?
