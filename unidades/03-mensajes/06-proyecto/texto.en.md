---
original: 1834ddc95c55
---
Now you will run the LangChain version and compare its messages with the framework-free version. Installing is free and needs no account. If you can’t install, the output is in `proyecto/evidencia/`.

## Install and run {ejemplo}

From `proyecto/codigo/`, with Python 3.11 or newer:

```sh
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
python con_langchain.py
```

`requirements.txt` pins version 1.7.1 of `langchain`, 1.9.6 of `langchain-core` and 1.3.5 of `langgraph`.

## Compare

Put the `mensajes` block from `sin_framework.py` next to the messages from `con_langchain.py`. Match them by role: `user` with `human`, `assistant` with `ai` and `tool` with `tool`. In case 2, find the tool message for the rejection and copy its text. The full instructions are in `proyecto/practicas.en.md`, unit 3.

## Takeaway {llevarte}

Both versions produce the same conversation. What changes is who writes each piece.
