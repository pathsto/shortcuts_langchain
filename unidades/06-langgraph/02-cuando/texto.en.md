---
original: 3288ca100f4a
---
The LangGraph documentation distinguishes two ways of working. In a **workflow**, the order of the steps is written in advance. In an **agent**, the model decides what to do and when to stop.

## What each gains and loses

An agent adapts to requests you didn’t foresee, but it is less predictable: it may take an extra turn or skip a step. A workflow always does the same thing, which makes it easier to test and to explain.

==If you know the order in advance, write it down; let the model decide only what you don’t know.==

## Cancellation as a workflow {ejemplo}

To cancel, the order is known: look up, check the status, ask, and only then cancel. There is no need for a model to discover it in every conversation. What is ambiguous is Lucía’s message: she might say “the one with the flask” instead of “A-1002”. That is where a model helps.

## Takeaway {llevarte}

Use the model to understand the request and the graph to carry it out.
