---
original: 115909e9a380
---
The model doesn’t receive loose text: it receives an ordered list of messages, each with its role, and rereads all of it on every turn.

# Case: Lucía’s conversation, message by message

LangChain has one class per role. It also accepts dictionaries with `role` and `content`, which is what `sin_framework.py` uses.

| Class | `role` | Who writes it |
|---|---|---|
| `SystemMessage` | `system` | You: the instructions (`system_prompt`) |
| `HumanMessage` | `user` | The person, here Lucía |
| `AIMessage` | `assistant` | The model: text, tool requests or both |
| `ToolMessage` | `tool` | The loop, with a tool’s result |

This is the state at the end of case 1 in `con_langchain.py` (the output is in `proyecto/evidencia/salida-con_langchain.txt`):

| No. | Type | Content |
|---|---|---|
| 1 | `human` | “Hola, ¿dónde está mi pedido A-1002? Si todavía no salió, cancelalo.” (Where is my order A-1002? If it hasn’t shipped yet, cancel it.) |
| 2 | `ai` | Empty text; requests `consultar_pedido` |
| 3 | `tool` | Status `preparando`, product Termo 1 L |
| 4 | `ai` | Empty text; requests `cancelar_pedido` |
| 5 | `tool` | `ok: true`, reason “cancelado ahora” (cancelled now) |
| 6 | `ai` | “Tu pedido A-1002 (Termo 1 L) seguía en preparación y quedó cancelado.” (Your order was still being prepared and is now cancelled.) |

The system message isn’t in that list: `create_agent` puts it first in every call to the model. That is why the local trace counts 2 messages in the first call, the system message and Lucía’s.

## How to read the list

- Every `ai` with requests is followed by one `tool` per request.
- An `ai` with empty text isn’t an error: what it says is in `tool_calls`.
- The last `ai` is the only thing the model tells Lucía, and even so the project builds the reply from the shop’s facts.

To see it without installing anything, run `python3 sin_framework.py` from `proyecto/codigo/`. The `mensajes` block shows the same sequence with `user`, `assistant` and `tool`.

## Takeaway

If you want to know why the model did something, read, in order, the list of messages it received.
