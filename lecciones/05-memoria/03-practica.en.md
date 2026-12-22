---
original: ed393d0c9143
---
# Variant

Use `conversacion` from `con_langchain.py` with the `INSISTE` script: the model looks up the order, asks to cancel A-1002, then asks for the same cancellation again with another id, and finally replies. For each list of decisions, predict what happens, how many cancellation attempts the shop logs and what state A-1002 ends up in:

1. `[True, True]`
2. `[True, False]`
3. `[True]`
4. `[True, True, True]`
5. `[True, "si"]`

# Transfer

A company approves expenses with an agent. A large expense needs two approvals: first from the department head and then from finance. Each approval is a separate pause.

1. Finance keeps yesterday’s “yes” and wants to use it for a new expense. Should it work?
2. The head approves and finance hasn’t answered yet. Is the expense paid?
3. Someone sends three approvals for an expense that only had two pauses. What should happen to the third?
