---
original: 884b5a2a9804
---
An agent has three pieces. You will spot them in the shop case before you see any code.

## Three pieces

The **model** reads the conversation and replies with text or with a request: “call `consultar_pedido` with A-1002”. It doesn’t run anything itself.

A **tool** is one of your functions, with a name, a description and arguments. Your code runs it and hands the result back to the model.

The **loop** repeats three steps: ask the model, run what it requested and add the result to the conversation. It ends when the model replies without requesting anything. ==The model proposes; your code decides what runs.==

## The gate {ejemplo}

In the fictional shop, `consultar_pedido` only reads. `cancelar_pedido` changes something that is hard to undo. So when the model asks to cancel, the loop stops and asks the customer: “Do you confirm cancelling A-1002?” It runs only after a “yes”.

That gate lives in the loop, not in the model’s instructions. A model can disobey an instruction, but it cannot skip code it doesn’t get to run.

## Takeaway {llevarte}

If an action can’t be undone, the confirmation belongs in the code that runs the tools.
