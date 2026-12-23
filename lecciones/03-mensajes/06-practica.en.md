---
original: fc38124f84ff
---
# Variant

Without running anything, build the side-by-side table for the `CANCELA_DE_UNA` script with `decisiones=[False]` in both versions.

1. How many rows does it have?
2. Copy the content of the tool message in each version.
3. Which steps in the `traza` of `sin_framework.py` have no message?

# Transfer

Another system stores its conversations with these roles: `instructions`, `customer`, `bot` and `result`. This is a log:

| No. | Role | Content |
|---|---|---|
| 1 | `instructions` | “You are a gym’s assistant.” |
| 2 | `customer` | “I want to move my 6 pm class to 7 pm.” |
| 3 | `bot` | “Let me check” and a `move_class` request with id `m1` |
| 4 | `result` | id `m1`: “no spots at 7 pm” |
| 5 | `result` | id `m2`: “moved” |
| 6 | `bot` | “Done, I moved you to 7 pm.” |

1. Translate each role into a LangChain class.
2. Which row breaks the pairing rules?
3. What does row 6 say that can’t be believed?
