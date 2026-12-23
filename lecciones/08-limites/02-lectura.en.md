---
original: 7c8997f9d360
---
# A real counter with invented data

`tokens_simulados` does not infer tokens by counting words. The fake model
returns three messages with hand-written counts and a callback
accumulates them.

Run this in `proyecto/codigo` with the dependencies in
`requirements.txt`. No API key is needed.

```python
from limites import tokens_simulados

usage, cost = tokens_simulados()
print(usage["input_tokens"], usage["output_tokens"])
print(usage["total_tokens"])
print(f"{cost:.5f}")
```

## Read the result

Read the lines as `1650 90`, `1740` and `0.00630`. The total already
includes both directions. Do not add it again.

Each `AIMessage` carries `usage_metadata`. The script sets `model_name`
in `response_metadata` so `UsageMetadataCallbackHandler` groups by
`modelo-guionado`.

The fake model gets the same greeting each time. The rise from 400 to 700 is
simulated. With a provider you would need to check what usage it reports.
