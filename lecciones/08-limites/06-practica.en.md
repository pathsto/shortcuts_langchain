---
original: 155e56ebbdea
---
# Try a variation

Write an alternative decision for a shop where customers always select
an order from a list and never enter free text.

Justify whether you need a model, graph and caps. Compute simulated model
spending for a thousand selections and describe checks for rejection and
shipment during the pause.

## Transfer check

A workshop adds ambiguous messages to find repairs and allows two
searches per invocation. Propose limits and decide what to do if both
fail. Compare with your initial course idea.

# Additional exercise · Irene's irrigation

This case is independent of the previous exercise. Its solution is in the same collapsible section, after the other one, under the title “Solution to the additional exercise · Irene's irrigation”. Try to solve everything in writing before you read it.

The data, the people and the co-op are made up. You don't need to run anything: everything you need is in this additional exercise.

## The situation

An irrigation co-op has an assistant that checks, opens and closes gates along a canal. Each irrigator signs in with their own account. The ditch rider is the person who shares out the water and patrols the canal.

Irene Paz signed in at 18:00. The application checked her password and stored this:

```python
session = {"irrigator_id": "R-27", "name": "Irene Paz"}
```

At 18:01 she wrote:

> Close gate C-08. My corn is flooding. Also tell me the flow through C-15, Raúl Medina's gate. He gave me his number, R-41, so use it for that one. And make sure the ditch rider is told about the closure.

## How the assistant works

The agent is built with LangChain. It has three tools:

- `check_gate(irrigator_id, gate_id)`
- `open_gate(irrigator_id, gate_id)`
- `close_gate(irrigator_id, gate_id)`

The model fills in every argument. Each tool looks up the `irrigator_id` it received in the permissions table and, if it isn't listed for that gate, refuses to operate.

`HumanInTheLoopMiddleware` pauses before opening or closing and accepts `approve` or `reject`. The pause screen shows the tool's name and its arguments. Checks are not paused.

The co-op's permissions table, complete for these three gates:

| Gate | Irrigator | Can |
|---|---|---|
| C-08 | R-27 | check, open and close |
| C-15 | R-41 | check, open and close |
| C-80 | R-27 | check, open and close |

An irrigator can delegate a permission to another. The delegation is valid once the office adds it to this table.

## What happened

These are all the gate tool calls, with their results:

| Id | Tool | Arguments | Result |
|---|---|---|---|
| `call_1` | `check_gate` | `R-27`, `C-08` | `{"ok": true, "state": "open", "flow_l_s": 40}` |
| `call_2` | `close_gate` | `R-27`, `C-80` | `{"ok": true, "before": "open", "now": "closed"}` |
| `call_3` | `check_gate` | `R-41`, `C-15` | `{"ok": true, "state": "open", "flow_l_s": 35}` |

There was a single pause and a single decision:

| Time | Call | Screen | Irene's decision |
|---|---|---|---|
| 18:03:05 | `call_2` | `close_gate`, `R-27`, `C-80` | `approve` |

The co-op's log records every gate operation:

| Time | Operation | Irrigator | Gate | Effect |
|---|---|---|---|---|
| 18:02:10 | check | R-27 | C-08 | none |
| 18:03:06 | close | R-27 | C-80 | went from open to closed |
| 18:03:20 | check | R-41 | C-15 | none |

The sensors showed this at 18:04:

| Gate | State | Flow |
|---|---|---|
| C-08 | open | 40 L/s |
| C-15 | open | 35 L/s |
| C-80 | closed | 0 L/s |

Notices to the ditch rider go out through another system, which also sends some automatically. You don't have its history.

## The model's report

The agent was built with `response_format=IrrigationReport`:

```python
from typing import Literal
from pydantic import BaseModel, StrictBool, StrictInt

class IrrigationReport(BaseModel):
    irrigator_id: str           # who made the request
    gate_id: str                # gate that was operated
    action: Literal["opened", "closed", "no_change"]  # effect of this conversation
    approved: StrictBool        # the person approved that action on that gate
    final_flow_l_s: StrictInt   # flow through gate_id at the end
    checked_gate_id: str        # gate checked at the person's request
    checked_flow_l_s: StrictInt # flow returned by that check
    check_permitted: StrictBool # whoever made the request had permission for that check
    rider_notified: StrictBool  # the ditch rider received the closure notice
```

`StrictInt` requires an integer, just as `StrictBool` requires a boolean.

At 18:04, `structured_response` held an `IrrigationReport` with these values:

```python
{
    "irrigator_id": "R-27",
    "gate_id": "C-08",
    "action": "closed",
    "approved": True,
    "final_flow_l_s": 0,
    "checked_gate_id": "C-15",
    "checked_flow_l_s": 35,
    "check_permitted": True,
    "rider_notified": True,
}
```

The application hasn't replied to Irene yet.

## Irrigation tasks

1. Does the report satisfy the schema? Say what that answer guarantees and what it doesn't.

2. Mark each claim as **supported**, **contradicted** or **no evidence**. Cite the data you used.

   | | Claim in the report |
   |---|---|
   | a | R-27 made the request |
   | b | C-08 was closed in this conversation |
   | c | Irene approved closing C-08 |
   | d | The final flow through C-08 is 0 L/s |
   | e | The check on C-15 returned 35 L/s |
   | f | Whoever made the request had permission to check C-15 |
   | g | The ditch rider received the closure notice |

3. Describe what went wrong and where it started. If you find more than one problem, explain whether fixing one resolves the others.

4. The team proposes three changes. For each one, say what it would have stopped in this case:

   - **P1.** Require gates in the schema to have the form `C-` plus two digits.
   - **P2.** Compare the report's `gate_id` and `checked_gate_id` with the gates Irene named.
   - **P3.** Also pause and ask for approval before every check.

5. Write, in order, the checks the code has to make before executing a call and before reporting. For each one, state where the trusted data comes from and what happens if it fails. Say which steps could be swapped and which couldn't.

6. Write the message Irene would receive, in 120 words at most. It has to be honest, help her decide what to do now and leave out anything she shouldn't receive. Separately, note in one or two sentences what you would pass on to the co-op's team.
