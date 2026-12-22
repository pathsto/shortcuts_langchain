---
original: 6084ead0a5ca
---
Project wrap-up. You will decide how you would build the shop assistant and compare your decision with what you wrote at the start. The full instructions are in `proyecto/practicas.en.md`, unit 8.

## Your report {ejemplo}

On one page, answer:

1. **With or without LangChain.** Compare `sin_framework.py` and `con_langchain.py`: what you handle by hand in each and which tests both pass.
2. **LangGraph.** Would you write the cancellation as a graph? Which part would you leave to the model?
3. **Caps.** Choose a `run_limit` for the model and for `consultar_pedido`, and justify them.
4. **Cost.** With the fictional price in `limites.py`, estimate 1,000 conversations of three turns.
5. **For production.** List what is missing: a real model, a persistent checkpointer, evaluations and whether you use LangSmith, and with which data.

## Before and after

Go back to the answer you kept from the first capsule. Which parts did you name, and which ones hadn’t you imagined?

## Takeaway {llevarte}

Choosing a framework is an engineering decision: you justify it with what it saves, what it costs and what you tested.
