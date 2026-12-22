---
original: d08e205de6f9
---
# What the model received on each turn

The last answer is short, yet the model saw six messages to write it.
Retrieve the steps from the callback rather than relying on console
width.

Run this in `proyecto/codigo` with the dependencies in
`requirements.txt`. No API key is needed.

```python
from runpy import run_path

t = run_path("traza_local.py", run_name="__main__")["traza"]
for r in t.runs.values():
    if r["tipo"] == "modelo":
        print(r["entrada"], r["salida"])
```

## Read the result

`on_chat_model_start` counts messages and `on_llm_end` records tool names
or text. Inputs are `2 mensajes`, `4 mensajes` and `6 mensajes`.

The system and user request first gain a lookup proposal and its result.
The cancellation request and result follow. Approval enables execution
without adding another human turn to the script.

`on_tool_start` and `on_tool_end` capture arguments and results. The `ms`
field measures duration, not tokens. Messages also vary in size.
