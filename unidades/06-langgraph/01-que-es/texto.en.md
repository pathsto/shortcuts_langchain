---
original: b7aa34d9692a
---
You have already used LangGraph without naming it: the shop’s pause is a LangGraph interrupt. Now you will look at it directly.

## A state graph

LangGraph is a low-level orchestration framework and a runtime for stateful agents. You describe the work as a graph: a shared **state**, **nodes** that are functions and **edges** that say which node comes next. In the same graph you can mix fixed steps with steps a model decides.

==LangGraph lets you write the order of the steps instead of leaving it to the model.==

## Underneath create_agent {ejemplo}

According to its signature, `create_agent` returns a `CompiledStateGraph`, a compiled LangGraph graph. That is why the agent has `invoke`, `get_state` and a `checkpointer`. LangChain builds that graph for you, with one node for the model and another for the tools.

## Takeaway {llevarte}

When a LangChain agent falls short, the next step is the graph it already had inside.
