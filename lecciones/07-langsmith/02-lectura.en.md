---
original: bca370522e46
---
# Two roots for Lucía

A pause splits the conversation into two invocations. Group steps by
parentage before counting conversations.

Run this in `proyecto/codigo` with the dependencies in
`requirements.txt`. No API key is needed.

```python
from runpy import run_path

data = run_path("traza_local.py", run_name="__main__")
t = data["traza"]
print(sum(r["padre"] is None for r in t.runs.values()))
print(data["config"]["configurable"]["thread_id"])
```

## Read the result

The last two lines are `2` and `hilo-traza`. Each step or run has an ID.
Follow `padre` to the root to find the trace for that invocation.

The thread groups both traces. The trajectory instead orders messages:
human request, model proposals, tool responses and final text.

The program slices `orden` to print only the second part at the end.
`runs` keeps both. Do not reconstruct the total from the last printout.
