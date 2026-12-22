---
original: 76400a841643
---
# Variant

Use the `INSISTE` script from `guiones.py` with `decisiones=[True, True]`: the model looks up the order, asks to cancel, Lucía approves, it asks for the same cancellation again, Lucía approves again and the model replies.

1. How many calls to the model are there?
2. How many messages does it receive in each one, counting the system message?
3. How many messages did it read in total?

# Transfer

Now the model requests two tools in the same turn: look up A-1001 and look up A-1002. Then it replies.

1. How many messages does it receive in the second call?
2. Does the 2n rule from the reading work? Why?
3. Edge case: if instead of two lookups the model requests a cancellation and Lucía rejects it, does the next call receive fewer messages because the tool didn’t run?
