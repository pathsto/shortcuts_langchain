---
original: bc515387add9
---
# A short printout can hide a long copy

A lookup result contains more than order status. Compare the original
keys with a minimal view for diagnosing routing.

Run this in `proyecto/codigo` with the dependencies in
`requirements.txt`. No API key is needed.

```python
from tienda import Tienda

for i in ("A-1002", "X"):
    row = Tienda().consultar(i)
    print(sorted(row))
    print({"estado": row.get("estado")})
```

## Read the result

A-1002 includes `cliente`, `producto` and `pedido_id` as well as
`estado`. The view keeps only `preparando`. X shows `None`, not the error
message.

`TrazaLocal.imprimir` clips visible output to 70 characters.
`on_tool_end` already stored the content in `runs`. Clipping the display
does not remove the copy.

Decide which fields you need before storage. Review inputs and metadata
too. Hiding outputs with `LANGSMITH_HIDE_OUTPUTS` does not sanitize a
custom callback.
