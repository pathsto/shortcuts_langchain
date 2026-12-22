---
original: c98fb1205925
---
Now you will run the LangChain version and compare its messages with those of the no-framework version. Installing is free and needs no account. If you can’t install, the output is in `proyecto/evidencia/`.

# Case: the rejection in both versions

From `proyecto/codigo/`, with Python 3.11 or newer:

```sh
python3 sin_framework.py
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
python con_langchain.py
```

`requirements.txt` pins `langchain` 1.7.1, `langchain-core` 1.9.6 and `langgraph` 1.3.5. This is case 2, where Lucía doesn’t confirm, side by side:

| `sin_framework.py` | `con_langchain.py` | Content |
|---|---|---|
| `user` | `human` | Lucía’s request |
| `assistant` | `ai` | Requests `consultar_pedido` |
| `tool` | `tool` | A-1002 being prepared |
| `assistant` | `ai` | Requests `cancelar_pedido` |
| `tool` | `tool` | The rejection |
| `assistant` | `ai` | “Entendido, no cancelé nada. Tu pedido A-1002 sigue en preparación.” (Understood, I cancelled nothing. Your order is still being prepared.) |

## Who writes the rejection

- Without a framework, the loop writes it: `{"rechazado": true, "motivo": "La persona no confirmó la cancelación."}`.
- With LangChain, `HumanInTheLoopMiddleware` writes it: “User rejected the tool call for `cancelar_pedido` with reason: La persona no confirmó la cancelación.”, with `status="error"`.

Each version has an `acciones` function that pairs each call with its result:

- The one in `sin_framework.py` parses the JSON of each result. If there was a rejection, the `rechazado` key is already there, because the loop wrote it.
- The one in `con_langchain.py` checks `status`. If it is `"error"`, it writes `{"rechazado": True}`; otherwise, it parses the JSON.

What reads the `rechazado` key is `veracidad.py`, for both versions, when it builds the reply to the person.

## Steps with no message

The `traza` of `sin_framework.py` has steps that aren’t messages: `pausa`, `decision` and `respuesta`. They happen in the loop, not in the conversation, and the model doesn’t see them.

## Takeaway

Both versions produce the same conversation. What changes is who writes each piece.
