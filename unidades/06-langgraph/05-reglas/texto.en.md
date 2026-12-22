---
original: 7c0ef2682bf6
---
LangGraph’s most surprising rule: on resume, the node doesn’t continue from the `interrupt()` line. It runs again from the start.

## What that implies

Everything before the `interrupt()` runs twice: once when pausing and once when resuming. The documentation asks for earlier side effects to be idempotent or, better, to go after the `interrupt()` or in a separate node. It also says not to wrap `interrupt()` in `try/except` and not to reorder several interrupts within a node.

==On resume, the node runs again from the start: anything with side effects goes after the interrupt() or in another node.==

## The test {ejemplo}

`efecto_antes_de_interrupt.py`, in the solutions, builds a node that cancels and then asks. Result: before anyone answers, the order is already cancelled. With a “no”, there are two cancellation attempts.

## Takeaway {llevarte}

Ask first, act afterwards, and if you can, act in another node.
