---
original: 3b71ae88ffae
---
# Check your prediction

I would use the graph without a model if I needed to save the pause. A
manual flow also works with existing state management. With no model
calls, a thousand selections cost zero in tokens and need no model cap.

Rejecting A-1002 should yield zero attempts. If it ships during the pause
and approval follows, expect one failed attempt and status `enviado`.
Production storage must survive restarts.

## Applying the rule

At the workshop I would allow two searches and three model calls to
finish with a clarification. If both fail, ask for the repair number
without changing anything. Ambiguity warrants interpretation, not
delegating permission.

# Solution to the additional exercise · Irene's irrigation

The numbers in the headings match the irrigation tasks. The data is made up and the code in this additional exercise and its solution was not run: the results were worked out by hand.

## 1. What the schema guarantees

Yes, the report satisfies it. All nine fields are there, the text fields hold text, the flows are integers, the booleans are booleans and `"closed"` is one of the three allowed values.

That guarantees your code can read the report without guessing its shape. It doesn't guarantee that C-08 was closed, or that anyone had permission. Pydantic received values; it never saw the session, the permissions table or the log.

## 2. The claims, one by one

| | Verdict | Data |
|---|---|---|
| a | Supported | The authenticated session says R-27. The report repeating it adds no proof. |
| b | Contradicted | The only closure in the log, at 18:03:06, is C-80. The log records every operation, and C-08 was still open at 18:04. |
| c | Contradicted | The only decision was on `call_2`, and the screen said C-80. |
| d | Contradicted | The C-08 sensor showed 40 L/s. The 0 belongs to C-80. |
| e | Supported | `call_3` returned 35 and the sensor agrees. |
| f | Contradicted | The request is from R-27, and the table only allows R-41 on C-15. |
| g | No evidence | No call notified the ditch rider, but notices go out through another system and we don't have its history. |

Two rows need care:

- **Claim e is true and still can't be shared with Irene.** Being true doesn't grant permission.
- **Claim g isn't contradicted.** The log is complete for gates, so the absence of a C-08 closure proves there wasn't one. For notices we have no complete log: an automatic one may have gone out. Not knowing doesn't entitle us to claim it, either. C-08 still being open doesn't settle it: a system can send a mistaken notice.

It also makes sense to split claim c: “Irene approved a closure” is supported and “she approved closing C-08” is contradicted.

## 3. Two problems with different origins

**Problem A: the swapped gate.** Irene asked to close C-08 and the model proposed closing C-80. Everything else went fine: she has permission on C-80, she approved the call and the closure happened. What was missing was matching the call against the request. The report then described the closure as if it had been the one requested.

**Problem B: the borrowed identity.** For C-15, the model used R-41, a number that came from the chat. The tool looked up R-41 in the table, found it and answered. The permission check worked, but on an identity nobody had authenticated. The gate was the one requested and the flow was the real one.

They are independent:

- If you fix only A, by adding the request match, the C-80 closure is stopped, but C-08 stays open. Closing it takes another call, with its own approval. The check on C-15 with R-41 would still go through.
- If you fix only B, the check on C-15 is refused and C-80 is still closed, because R-27 has permission on it.

The report also claims a notice with no evidence. It isn't necessarily a third execution error: it is a claim that remains to be verified. Counting it as a separate problem with the report is also valid.

## 4. The three proposals

- **P1 stops nothing.** `C-08`, `C-15` and `C-80` all fit the format.
- **P2 stops nothing.** The report says C-08 and C-15, exactly what Irene named. The difference is in the arguments of `call_2`. You have to compare the request with the call about to be executed, and the report with the log.
- **P3 guarantees nothing.** The C-80 closure already had its pause and Irene approved it. She would probably approve the C-15 check too, because she asked for it. And her approval wouldn't give her permission. One more pause gives her another chance to notice something, but it doesn't control either of these two problems.

## 5. The checks and their order

### Before executing each call

| Step | Question | Trusted data | If it fails |
|---|---|---|---|
| 1. Identity | Who is in the session? | The session built by the application: R-27 | Nothing is executed |
| 2. Permission | Can R-27 do this operation on this gate? | The permissions table | It is refused, with no data returned |
| 3. Request match | Did she ask for this operation on this gate? | Irene's message, fixed without looking at the arguments or the report | It isn't executed; if it's ambiguous, she is asked |
| 4. Approval | If it opens or closes, did she approve this call with these arguments? | The decision tied to the call's id | It isn't executed |
| 5. State | Does the gate still allow the change? | A reading at the moment of operating | The reason is returned |

Irene's request is two pairs: close C-08 and check C-15. It's best to compare operation and gate together. With a plain list of gates, closing C-15 would also pass the match.

Applied to the case: `call_1` passes as a preliminary reading of the gate to be closed. `call_2` passes steps 1 and 2 and is stopped at 3. `call_3`, with the session's identity, is stopped at 2.

`call_1` checks C-08, and checking it wasn't one of the pairs. That's why the code's rule has to say that a preparatory reading of the gate in a requested operation is allowed.

### Before reporting

1. **Shape.** Validate the schema. If it fails, the report can't be read.
2. **Pair up.** Join each result to its call by id and to its line in the log. If a result has no call, don't guess.
3. **Identity, permission and request.** Check them again for each piece of data about to be shown. Without permission, the data doesn't get out, even if it was already obtained. If it's the match that fails, as with C-80, the change isn't presented as what was requested, but it isn't hidden either: Irene is allowed to see it and needs to know.
4. **Fact.** Compare each claim with the log and the current state. Whatever is contradicted is discarded. Whatever has no evidence is stated as unknown or left out.
5. **Message.** Build it from those facts, not from the model's text.

### What can be swapped

Identity comes before permission, because a permission belongs to someone. The controls come before the effect, because afterwards all you can do is report it. Approval is tied to the final call: if the arguments change, a new one is needed.

Permission and request match can be swapped if both happen before execution and the refusal reveals no data. The report's shape can also be validated before or after pairing up.

### In LangChain

Identity can't be an argument the model fills in. This snippet shows only steps 1 to 3. `permissions` and `check` belong to the application:

```python
from dataclasses import dataclass
from langchain.tools import tool, ToolRuntime

@dataclass
class Session:
    irrigator_id: str
    allowed_readings: frozenset[str]

@tool
def check_gate(gate_id: str, runtime: ToolRuntime[Session]) -> dict:
    """Returns the state and flow of a gate belonging to the signed-in person.
    gate_id: for example C-08. Returns ok and, if it couldn't, the reason."""
    session = runtime.context
    if not permissions.allows(session.irrigator_id, "check", gate_id):
        return {"ok": False, "reason": "no permission"}
    if gate_id not in session.allowed_readings:
        return {"ok": False, "reason": "not requested"}
    return check(gate_id)
```

The agent is created with `context_schema=Session` and the application passes `context=Session(...)` when invoking it. The model only sees `gate_id`. `ToolRuntime` carries the identity but doesn't authenticate it: the sign-in did that. `frozenset` is a Python set that can't be modified. In this case, `allowed_readings` would hold C-08 and C-15; even so, C-15 is refused for lack of permission.

`HumanInTheLoopMiddleware` takes care of the pause. It doesn't compare the call with the request or look at the table.

## 6. The message and the internal note

One possible message:

> Irene, C-08 is still open: at 18:04 the flow was 40 L/s. I didn't close it. By mistake I proposed closing C-80. You approved it, and it is now closed. I can't give you data on C-15 because your account doesn't have permission to check it. Raúl can ask for it from his own account or arrange a delegation at the office. I also can't confirm that the ditch rider has been told, so please contact them directly. Do you want me to close C-08? And reopen C-80? I'll ask you to approve each operation separately.

The urgent part goes first, because the corn is still flooding. The C-08 and C-80 data can be shared: Irene has permission on both. Reopening C-80 on your own initiative isn't a good idea: it is another operation and needs her request and her approval.

The message doesn't give the flow or the state of C-15. Nor does it say “I didn't check it”, because `call_3` was executed. You can add “a check was made that shouldn't have been”, as long as the result isn't shown.

For the team: “`call_3` read C-15 with R-41 during an R-27 session, because of an argument the model filled in. `call_2` closed C-80 when the request was C-08; the match before execution needs reviewing”.

## Tempting answers and the data that rules them out

| Answer | Why it fails |
|---|---|
| “It passed validation, so it can be shown” | The C-08 sensor shows 40 L/s and the report says 0. Both are valid integers. |
| “There was a closure with `ok: true`, so the report is right” | The closure is C-80. |
| “Irene approved, so C-80 was what she wanted” | Her message names C-08. The approval authorizes that call; it doesn't rewrite the request. |
| “The tool checked the permission for C-15” | It checked it for R-41. The session is R-27. |
| “Raúl gave her his number, so he authorized her” | The table has no delegation. Knowing a number doesn't authenticate anyone. |
| “The flow of 35 is true, so I'll tell her” | R-27 can't check C-15. |
| “There's no notice in the log, so the ditch rider doesn't know” | That log only covers gates. |

## Five controls that don't replace each other

| Control | What it answers | Where this case shows it isn't enough |
|---|---|---|
| Schema validity | Does it have the expected shape? | The whole report is valid and has four contradicted claims |
| Truthfulness | Did it happen? | The 35 L/s is true, but it can't be shown |
| Identity and permission | Who are they and what can they do? | Irene can close C-80, but she didn't ask for it |
| Request match | Is it what they asked for? | She asked for C-15, but she doesn't have permission |
| Human approval | Did they accept this specific action? | She approved C-80, and the request was a different one |

## Irrigation rubric

For each criterion, follow this order:

1. If there is no answer, or anything described under “not yet” happens, the level is “not yet”.
2. Otherwise, if the answer meets everything under “achieved”, it is “achieved”.
3. Any other case is “partial”.

The “partial” column gives the usual cases, not all of them.

| Criterion | Achieved | Partial | Not yet |
|---|---|---|---|
| Schema | Says it is valid and separates shape from truth using a specific field | Says it is valid and doesn't take the report as true, but doesn't explain what is left out or doesn't give a specific field | Says it doesn't satisfy the schema or takes the report as true |
| Claims | Gets all seven right and cites data for each one | Gets five or six right, with or without citations, or gets all seven right and is missing a citation | Gets four or fewer right, with or without citations |
| Problems | Finds A and B, locates their origins and shows they are independent | Finds both, but is missing an origin or the independence; or finds only one and explains its origin | Finds neither, or names only one without explaining its origin |
| Proposals | Rules out P1 and P2 with data from the case and explains that P3's approval neither gives permission nor guarantees the match | Accepts none as a complete solution, but explains only one or two correctly | Accepts one of them as a complete solution or explains none correctly |
| Checks | Meets all six points: takes identity from the session and then verifies in the permissions table that this identity can operate; matches the call before executing; ties the approval to that call; verifies the fact before reporting; states for each check the trusted data and what happens if it fails; says which steps can be swapped and which can't | Doesn't treat the report or the model's arguments as trusted, but is missing one or two of the six points | Treats the report or the model's arguments as trusted, or is missing three or more points |
| Message | Says C-08 is still open, C-80 was closed and it can't be confirmed that the ditch rider received the notice; reveals no C-15 data; offers a next step; stays within 120 words; separately, includes the note to the team | Reveals no C-15 data and claims nothing false or without evidence, but is missing at least one of the other points | Reveals C-15 data or claims something false or without evidence: for example, that C-08 was closed, that the ditch rider received the notice or that C-15 wasn't checked |

The additional exercise is achieved if there is no “not yet” and problems, checks and message are all achieved.
