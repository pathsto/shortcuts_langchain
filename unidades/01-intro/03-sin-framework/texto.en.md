---
original: 6a6258aff17c
---
Follow the request from Lucía, a fictional customer, step by step. This is how `sin_framework.py`, the project’s program, works. It uses only the Python standard library.

## Step by step {ejemplo}

1. Lucía writes: “Where is my order A-1002? If it hasn’t shipped yet, cancel it.”
2. The model requests `consultar_pedido("A-1002")`. The loop runs it and gets “preparando” (being prepared).
3. The model requests `cancelar_pedido("A-1002")`. The loop does **not** run it: it saves the state and returns the question.
4. Lucía answers “yes”. The loop resumes, cancels and hands the result to the model.
5. The model replies: “Your order has been cancelled.”

## What you wrote yourself

In under 200 lines you wrote the message list, the mapping from each request to a function, the pause, saving the state as JSON and a cap on model calls.

The model in this example is a ==scripted double==: it returns answers written in advance. That makes the example free and repeatable. It doesn’t test whether a real model would choose well. It tests that your loop does the right thing with each answer.

## Takeaway {llevarte}

An agent without a framework is a loop you write yourself. The hard part isn’t calling the model but pausing, saving and resuming without running too much.
