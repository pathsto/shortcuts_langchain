---
original: 60dd24131674
---
# Variant

1. Initial cut at message 7, a `tool`; it skips to 8. Only the final reply remains, `assistant`.
2. Initial cut at message 4, `assistant` (cancel). 5 remain: that request, its `tool`, the second request, its `tool` and the reply.
3. `n=0` puts the cut at the end: an empty list remains.
4. None. In all three cases, the model no longer knows what Lucía asked for.

The function respects the pairing rule, but it doesn’t protect what matters. A real trim keeps the first human message or a summary, and decides by whole pairs.

# Transfer

| Data | Decision | Why |
|---|---|---|
| a | Long-term store | It is a preference the shop doesn’t keep and it helps in other conversations |
| b | It already lives in the shop | The source of truth is the shop’s log; a copy can go stale |
| c | Nowhere in the agent | It is sensitive data the agent doesn’t need |
| d | Long-term store | Another useful preference, with little risk |
| e | No | A summary can be stale or wrong: A-1001 has shipped. That fact gets looked up |

Case e shows the risk of trusting a summary: an order’s status is reread from the shop, as with validation at action time.
