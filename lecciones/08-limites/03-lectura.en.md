---
original: 2a5eb550a5a8
---
# Five requests, two lookups

The `BUCLE` script requests one lookup per turn even after an error.
Compare proposals with operations recorded by the shop.

Run this in `proyecto/codigo` with the dependencies in
`requirements.txt`. No API key is needed.

```python
from limites import bucle_con_limite, bucle_con_dos_limites

print(bucle_con_limite(3)[:2])
print(bucle_con_dos_limites(2, 5)[:2])
```

## Read the result

The pairs are `(3, 3)` and `(5, 2)`. The first counter counts model
messages with calls. In this script each such message requests exactly
one.

`ToolCallLimitMiddleware` blocks the third and subsequent lookups. Its
`continue` behavior returns an error to the model but allows another
turn.

`ModelCallLimitMiddleware` uses `run_limit` and `exit_behavior="end"` to
end the invocation. The cap does not specify how many tokens a response
may contain.
