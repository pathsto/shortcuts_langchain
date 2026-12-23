---
original: 7690a269abce
---
You will serve two fictional customers with the same agent: Lucía wants to cancel A-1002 and Tomás wants to cancel A-1004. The full instructions are in `proyecto/practicas.en.md`, unit 5.

# Case: two threads, a fake model that knows nothing about threads

1. Add Tomás’s order A-1004 to the shop, being prepared.
2. Invoke the agent with `thread_id="lucia"` and then with `thread_id="tomas"`. Both end up paused.
3. Resume in reverse: first Tomás says “no”, then Lucía says “yes”.
4. Check that A-1002 is cancelled, that A-1004 is still being prepared and that each thread has its own messages.

## The trap

The checkpointer keeps threads apart, but the fake model has a single list of answers and hands the next one to whoever asks. That is why the script is written in the order in which the agent will request answers, not by customer:

| Request to the fake model | Thread | Answer |
|---|---|---|
| 1 | Lucía | Look up A-1002 |
| 2 | Lucía | Cancel A-1002, and it pauses |
| 3 | Tomás | Look up A-1004 |
| 4 | Tomás | Cancel A-1004, and it pauses |
| 5 | Tomás | “Entendido, Tomás: no cancelé el pedido A-1004.” (Understood, Tomás: I didn’t cancel order A-1004.) |
| 6 | Lucía | “Lucía, tu pedido A-1002 quedó cancelado.” (Lucía, your order A-1002 is cancelled.) |

The repo’s solution does exactly this. Its output, in `proyecto/evidencia/salida-solucion-dos_hilos.txt`, shows both final states and 6 messages per thread.

## Why 6 messages on each thread

Each thread has the person’s request, two model requests, two results and the final reply. Neither sees the other’s messages.

## Takeaway

The checkpointer keeps conversations apart. Anything they share, like a fake model or a global variable, can mix them up.
