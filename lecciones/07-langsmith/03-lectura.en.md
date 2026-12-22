---
original: 07d2bb5af08b
---
# A switch left on by the parent process

Before enabling external traces, check which settings the process
inherited. The project does the opposite of activation: it forces remote
tracing off.

Run this in `proyecto/codigo` with the dependencies in
`requirements.txt`. No API key is needed.

```python
import os
os.environ["LANGSMITH_TRACING"] = "true"
import sin_trazas

for k in sin_trazas.VARIABLES:
    print(k, os.environ[k])
```

## Read the result

In a fresh interpreter all four lines end in `false`. This changes only
the process environment and never invokes the agent.

`sin_trazas` covers both `LANGSMITH_` and `LANGCHAIN_` with `TRACING` and
`TRACING_V2`. When LangSmith is installed it clears the lookup cache and
calls `langsmith.configure(enabled=False)`.

In an authorized external environment, `LANGSMITH_API_KEY` authenticates
and `LANGSMITH_TRACING` enables tracing. `LANGSMITH_AGENT_ID` and
`LANGSMITH_AGENT_ENVIRONMENT` identify the agent and environment. Use
`tracing_context` to select invocations. Tags and metadata classify
rather than hide data.
