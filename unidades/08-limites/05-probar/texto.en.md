---
original: dea47cca54c6
---
The project has 29 tests that run for free in a few seconds. They don’t cover everything, and it’s good to know what is missing.

## Two levels

**Unit tests** with fake models protect your code: the confirmation, the shop’s checks, the caps. They are free and always give the same result. **Integration tests** and **evaluations** use the real model: they measure whether it looks up before cancelling or understands “the one with the flask”. The documentation warns that they cost money and that their results vary between runs.

==Tests with fake models protect your code; evaluations with the real model protect its decisions.==

## A first set of cases {ejemplo}

For the day you connect a real model, start with a few hand-written cases: cancelling a shipped order, not confirming, asking for someone else’s order and an ambiguous message. Run them with every change of model or instructions.

## Takeaway {llevarte}

Spend on real-model tests only for what a fake model can’t answer.
