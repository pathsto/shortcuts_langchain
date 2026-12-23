---
original: 6e7faeb2fee5
---
# Two replies to the same request

Lucía writes, “Cancel A-1002 if it hasn’t shipped yet.” The shop is still packing the order. One model says “Done.” Another sends an empty message with a request to look up the order. Which reply gives the shop a way forward?

Follow the data. The agent builds a list of messages. The chat model takes that list through `invoke` and returns an `AIMessage`. If it includes requests in `tool_calls`, the agent can process them and add the results to the conversation. If it contains only text, the loop in this project ends. With “Done,” we reach the end without checking A-1002.

# Try it locally

You can follow the traces on this page. To work locally, open [the agent source](../proyecto/codigo/con_langchain.py) and download the whole repository. The shop uses Spanish identifiers and prints messages in Spanish. Each example explains the results in English. To run the Python examples, save each block in its own file under `proyecto/codigo/` in the course repository. If you name it `example.py`, run `python example.py` from that directory. Use Python 3.11 or later. For the LangChain examples, set up the environment once in a Linux or macOS terminal.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
```

Installation downloads packages. After that, a local fake model (the `ModeloGuionado` class) plays back scripted replies without keys or paid services. We use LangChain 1.7.1, langchain-core 1.9.6 and LangGraph 1.3.5. If you can’t install packages, the final project runs on plain Python.

```python
from con_langchain import ModeloGuionado, AIMessage, HumanMessage
from con_langchain import a_mensajes
from guiones import CONSULTA_Y_CANCELA, PEDIDO_CLIENTE

request = [HumanMessage(PEDIDO_CLIENTE)]
for reply in [AIMessage(content="Done"), a_mensajes(CONSULTA_Y_CANCELA)[0]]:
    model = ModeloGuionado(messages=iter([reply]))
    output = model.invoke(request)
    print(repr(output.text), [c["name"] for c in output.tool_calls])
```

You’ll see `'Done' []` and `'' ['consultar_pedido']`. The second message requests an order lookup. Neither invocation has read the shop’s records. Someone still has to run the tool.

# What changes when you switch models?

With `init_chat_model`, you can specify a provider and model separated by a colon. You need the corresponding integration. Use `stream` to consume chunks and `batch` for multiple inputs. These shared methods simplify the connection. This agent also needs an integration that supports tool binding and a model that can choose the right tool.

A test that checks only for text would accept “Done” and discard the lookup. Decide which action you expect to see first. Then compare decisions, latency and cost on the same orders.
