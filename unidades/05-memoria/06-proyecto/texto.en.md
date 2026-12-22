---
original: 335744c1a5f6
---
You will serve two fictional customers with the same agent: Lucía wants to cancel A-1002 and Tomás wants to cancel A-1004. The full instructions are in `proyecto/practicas.en.md`, unit 5.

## What to do {ejemplo}

1. Add Tomás’s order A-1004 to the shop, being prepared.
2. Invoke the agent with `thread_id="lucia"` and then with `thread_id="tomas"`. Both end up paused.
3. Resume in reverse: first Tomás says “no”, then Lucía says “yes”.
4. Check that A-1002 is cancelled, that A-1004 is still being prepared and that each thread has its own messages.

## The trap

The scripted double has a single list of answers and knows nothing about threads. Before running, write down the order in which answers will be requested. If the order is wrong, the fake model will give Lucía the answer meant for Tomás.

## Takeaway {llevarte}

The checkpointer keeps conversations apart. Anything they share, like a double or a global variable, can mix them up.
