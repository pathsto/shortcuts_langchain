---
original: b7b1db52b0ef
---
# Variant

| Decisions | What happens | Attempts | A-1002 |
|---|---|---|---|
| `[True, True]` | Both pauses are resolved; the second cancellation returns “ya estaba cancelado” (was already cancelled) | 2 | `cancelado` |
| `[True, False]` | The first one cancels; the second is rejected and doesn’t run | 1 | `cancelado` |
| `[True]` | The first one cancels; at the second pause a decision is missing and `FaltaConfirmacion` is raised | 1 | `cancelado` |
| `[True, True, True]` | It runs like the first one and at the end raises `ValueError`: 1 decision left over | 2 | `cancelado` |
| `[True, "si"]` | `ValueError` before starting: `"si"` isn’t a boolean | 0 | `preparando` |

Look at the order of the checks. The type is validated before touching anything, but the count is only known at the end, when the tools have already run. That is why, with `[True, True, True]`, the error arrives with the order already cancelled.

# Transfer

1. No. Each pause has its own id and its own decision; yesterday’s “yes” answered a different question.
2. No. As long as the second pause has no answer, the payment doesn’t run.
3. Reject it as an error. A leftover decision means whoever is answering thinks there was another question, and that is worth checking.

The rule is the same as in the shop: one pause, one id, one decision, on the same thread.
