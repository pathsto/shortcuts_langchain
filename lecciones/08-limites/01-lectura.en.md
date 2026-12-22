---
original: 17b6bb14750c
---
# The cost of asking again

Three thirty-token answers do not cost the same if each carries more
history. Reproduce the calculation in `limites.py` with fictional dollar
rates per million.

Run this in `proyecto/codigo` with the dependencies in
`requirements.txt`. No API key is needed.

```python
inputs = [400, 550, 700]
costs = []
for n in inputs:
    costs.append((n * 3 + 30 * 15) / 1_000_000)
print(costs)
print(round(sum(costs), 6))
```

## Read the result

Turns cost 0.00165, 0.00210 and 0.00255. Each has 150 more input tokens
than the previous one, adding 0.00045.

Cross-check: 1650 input times 3 and 90 output times 15 add up to 6300
before division by one million. Total: US$0.0063.

This covers only those simulated calls. A retry processing history again
or a paid lookup service would require another line item.
