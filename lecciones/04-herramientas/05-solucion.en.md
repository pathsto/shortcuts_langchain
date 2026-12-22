---
original: 887b7382347b
---
# Variant

1. 20: they are two operations with different keys.
2. 10: the second and third find the key and return the stored result.
3. 10, and staying silent isn’t correct. The same key arrived with another amount: it isn’t a retry, it is a mistake by the caller. The safest thing is to reject it with a clear reason. Stripe does that when a key is reused with different parameters.

To detect it, also store the arguments along with the result and compare them before returning what was stored.

# Transfer

| Action | Idempotent? | How to make it safe |
|---|---|---|
| a | Yes | Setting it to 7 twice leaves the alarm at 7 |
| b | No | Change it to an absolute time, for example `set_alarm("07:10")`, or use one key per snooze request |
| c | Yes | Turning off a light that is off changes nothing |
| d | No | One key per order, for example with the date and the reason, to recognise the retry |

The rule that keeps coming back: actions that lead to a final state, like “cancelled”, “7:00” or “off”, tend to be idempotent. Those that add or count from the current state need a key.
