---
original: 70680113da1d
---
In LangChain you don’t save the state by hand. You hand it to a checkpointer, and each conversation is identified by a `thread_id`.

# Case: one agent, two conversations

The **checkpointer** saves the state after each step. The **thread_id** says which conversation it belongs to:

```python
agente = create_agent(modelo, herramientas, checkpointer=InMemorySaver())
config = {"configurable": {"thread_id": "lucia-1"}}
agente.invoke({"messages": [...]}, config=config)
```

If you invoke again with the same `thread_id`, the agent continues that conversation. With another one, it starts from scratch. The test `test_hilos_separados` invokes the agent on thread `a` and then asks for the state of thread `b` with `agente.get_state(...)`: its values are empty.

## The idea without installing anything

A checkpointer behaves like a dictionary from thread to state. This imitation is enough to reason with:

```python
saved = {}  # thread_id -> state

def run_turn(thread, text):
    state = saved.get(thread, {"messages": []})
    state["messages"].append(text)
    saved[thread] = state
    return len(state["messages"])

print(run_turn("lucia", "Hi"))            # 1
print(run_turn("lucia", "What about A-1002?"))  # 2
print(run_turn("tomas", "Hi"))            # 1
```

Lucía and Tomás use the same agent without seeing each other, because each has their own thread. Without a checkpointer there is no memory between invocations and no pauses to resume; the human-in-the-loop documentation asks for it explicitly.

## Takeaway

One thread_id per conversation, and a checkpointer that remembers it.
