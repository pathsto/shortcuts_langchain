---
original: 5496695caff9
---
An agent doesn’t make one model call: it makes several, and each one costs money.

## The sum

Each call charges for input tokens and output tokens, each at its own price. Since every turn resends the history, the input grows even when the reply is short. On top of that come retries and tools that call paid services.

==An agent’s cost grows with the number of turns, not just with the length of the reply.==

## An example with made-up numbers {ejemplo}

`limites.py` simulates three turns with 400, 550 and 700 input tokens and 30 output tokens each: 1,650 in and 90 out. At a fictional price of 3 dollars per million input tokens and 15 per million output tokens, that comes to US$0.0063. The tokens and the price are made up: they are for practising the calculation, not for budgeting.

## Takeaway {llevarte}

To estimate cost, count the turns as well as the words.
