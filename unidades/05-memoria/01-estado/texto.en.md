---
original: 3911a484c6ee
---
To pause and carry on later, the agent needs to know where it left off. That is its state.

## What it holds

In `create_agent`, the state has at least `messages`, the conversation. With `state_schema` you can add your own fields. According to the documentation, the state is read at the start of each step and updated when it ends, for example after a tool runs.

==The state is what the agent knows about this conversation right now.==

## In the framework-free version {ejemplo}

`sin_framework.py` builds it by hand with a dictionary: `mensajes`, `pendiente`, `llamadas_modelo`, `fin` and `traza`. Since it is all text and numbers, it is saved with `json.dumps` and loaded with `json.loads`. That is how the pause survives between one request and the next.

## Takeaway {llevarte}

If you can save the state and load it again, you can pause the agent at any step.
