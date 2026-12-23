---
original: c24aea9b8286
---
# A report that passes validation and still lies

You want to count how many orders the assistant canceled. Searching each reply for “canceled” would also count “the order was already canceled.” A sentence might even refer to another order. Separate the order ID, the action attributed to this conversation and the reported confirmation.

On a compatible model you can request structured output with `with_structured_output`. For an agent, `response_format` lets you specify a schema and read the validated output in `structured_response`. Depending on the model and strategy, the provider can enforce the structure or the agent can obtain it through tool calls.

# Test the limits of the schema

This local experiment uses Pydantic, installed with the project dependencies. We validate a made-up reply without asking the fake model to generate data. Here “canceled” means this operation caused the change.

```python
from typing import Literal
from pydantic import BaseModel, StrictBool
from sin_framework import conversacion
from guiones import CONSULTA_Y_CANCELA

class Report(BaseModel):
    order_id: str
    action: Literal["canceled", "unchanged"]
    confirmed_by_customer: StrictBool

report = Report(order_id="A-1002", action="canceled",
                confirmed_by_customer=True)
requested_id = "A-1002"
if report.order_id != requested_id:
    print("Wrong order")
else:
    state, shop, model = conversacion(CONSULTA_Y_CANCELA, [False])
    decision, = [step[1] for step in state["traza"] if step[0] == "decision"]
    print(report.confirmed_by_customer == decision)
    print(shop.intentos_de_cancelar())
    print(shop.pedidos[requested_id]["estado"])
```

The requested ID comes from Lucía’s request. Set it independently of the report. This script has exactly one pause. The comma after `decision` requires exactly one decision in the trace. The shop log records operations and order IDs, so it can’t tell you what Lucía chose.

The object is created without error. Yet you get `False`, `[]` and `preparando` (being prepared). The boolean has the right type but contradicts the decision. There was no attempt and the shop is still packing the order. Exclude this report from the count.

Before using the ID, check that it matches the requested order. To credit a cancellation to this conversation, also look for the result of that operation. A canceled status alone can’t tell you who changed it or when.
