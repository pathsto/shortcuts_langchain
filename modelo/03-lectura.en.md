---
original: 77583047c304
---
# Freeze the scene before cancellation

A request arrives on the second turn. Read its three parts. The `name` identifies the operation, `args` specifies the order and `id` lets you match a result to this particular request. Two requests about A-1002 can have different IDs.

```python
from con_langchain import a_mensajes, conversacion
from guiones import CONSULTA_Y_CANCELA

call = a_mensajes(CONSULTA_Y_CANCELA)[1].tool_calls[0]
print(call["name"], call["args"], call["id"])
for decision in [False, True]:
    pauses, final, shop = conversacion(CONSULTA_Y_CANCELA, [decision])
    print(len(pauses), shop.intentos_de_cancelar(),
          shop.pedidos["A-1002"]["estado"])
```

The first line identifies the cancellation tool `cancelar_pedido`, A-1002 and `llamada_2`. So far you’ve only converted data. Then you ran two conversations from the same starting state, one for each decision.

The middle column of the output lists one order ID per cancellation attempt. Count the entries to read the table. An empty list `[]` means zero attempts and `['A-1002']` means one. Two entries for the same order would count as two attempts.

| Decision | Pauses | Cancellation attempts | Status |
|---|---|---|---|
| Reject | 1 | 0 | Being prepared |
| Approve | 1 | 1 | Canceled |

# Where each decision happens

In this agent, `HumanInTheLoopMiddleware` lets the lookup through and interrupts the cancellation. The agent keeps its state in memory. When the same thread resumes, the program supplies the decision for that interrupt. The list of booleans stands in for the person’s choices.

Even after approval, the shop checks that the order is still being prepared. If it has shipped, the shop records the attempt and declines the change. With a rejection, the cancellation function never runs. Looking at the final status alone would lose that distinction.

The sample shop doesn’t authenticate Lucía or check ownership. A-1003 belongs to Tomás. Lucía’s confirmation gives her no authority over that order. In a real shop, verify identity and access before reading or changing records.
