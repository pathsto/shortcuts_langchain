---
original: 92d5518c3f26
---
In LangChain you don’t save the state by hand. You hand it to a checkpointer.

## Two pieces

The **checkpointer** saves the state after each step. The **thread_id** says which conversation it belongs to:

```python
agente = create_agent(modelo, herramientas, checkpointer=InMemorySaver())
config = {"configurable": {"thread_id": "lucia-1"}}
agente.invoke({"messages": [...]}, config=config)
```

If you invoke again with the same `thread_id`, the agent continues that conversation. With a different one, it starts from scratch.

==Without a checkpointer there is no memory between calls and no pause to resume.== The human-in-the-loop documentation explicitly requires one.

## In the project {ejemplo}

The test `test_hilos_separados` invokes the agent on thread `a` and then checks thread `b`: its state is empty. Lucía and another customer can use the same agent without seeing each other.

## Takeaway {llevarte}

One thread_id per conversation, and a checkpointer to remember it.
