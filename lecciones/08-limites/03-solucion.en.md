---
original: eb6fe82d697a
---
# Check your prediction

With one lookup and four turns, `(4, 1)` leaves three blocked. The script
continues despite errors.

With four allowed lookups and two turns, `(2, 2)` leaves zero tool
blocks. The model budget runs out first.

## Applying the rule

The search assistant produces one message, two proposals and one
execution. Sum `tool_calls` lengths to measure proposals. Counting
messages with calls would hide the second.
