---
original: 0b742d93c219
---
# Variant

1. It returns the same state, unchanged: with no decision, the pause continues and nothing runs.
2. `ValueError`: “la decisión tiene que ser True o False, no 'si'” (the decision has to be True or False). A string doesn’t decide, because in Python `"no"` is truthy too.
3. `TypeError`: a `Tienda` object can’t be converted to JSON.
4. It comes back as a list, `["A-1002", 2]`. JSON has no tuples, and code that expects a tuple may fail or compare wrongly.

Cases 3 and 4 explain two decisions in the file: the shop stays outside the state and the trace uses lists from the start, so what is saved and what is loaded are the same.

# Transfer

1. The current screen, what has been filled in on each one and an identifier for the rental.
2. The `datetime` and the set fail with `TypeError`; store them as ISO text, for example `"2026-12-22T10:30"`, and as a list. The tuple is saved, but comes back as a list.
3. Data that lives in another system and can change, like the price or whether the bike is still free. It is reread when confirming, just as `Tienda.cancelar` rereads the order.

The shop’s rule repeats: the state stores where the conversation stopped, not a copy of the world.
