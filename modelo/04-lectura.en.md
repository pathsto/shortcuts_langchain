---
original: e320889ae563
---
# A useful lie for testing the agent

What if the model announced a cancellation after a rejection? To reproduce the error, keep the script that claims success and change only the decision. That gives you a specific contradiction to look for in the application.

```python
from con_langchain import conversacion, respuesta_final
from guiones import CONSULTA_Y_CANCELA

pauses, final, shop = conversacion(CONSULTA_Y_CANCELA, [False])
message = final.value["messages"][-1]
print(message.text)
print(respuesta_final(final, shop))
assert len(pauses) == 1
assert shop.intentos_de_cancelar() == []
assert shop.pedidos["A-1002"]["estado"] == "preparando"
```

The first line says the flask order was canceled. The second says it wasn’t canceled because confirmation was missing. The first sentence comes from the script. The second draws on the results matched to each request and the shop’s records. The project shows Lucía the second sentence and keeps the first for debugging.

# How the fake model works

`GenericFakeChatModel` consumes an iterator. Each invocation takes the next message, even when the conversation takes an unexpected turn. The project converts dictionaries to messages with `a_mensajes` and creates a fresh iterator for each conversation. Reusing an iterator that’s already been read would start the next test partway through or leave it with no replies.

To let `create_agent` bind tools, the project subclass implements `bind_tools` and returns the fake model itself. The requests are already scripted. The actual tools and pause logic run according to what the script requests.

A test of the model’s last sentence alone would fail even though the shop acted correctly. And if the script always said the right thing, that same test could pass after an improper cancellation. That’s why we also check attempts and state.
