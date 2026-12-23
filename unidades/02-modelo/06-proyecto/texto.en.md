---
original: 864913f8aa92
---
First project step. You will run the agent without a framework and change the fake model’s script. You need Python 3.11 or newer and nothing else installed. The full instructions are in `proyecto/practicas.en.md`, unit 2.

## Run the case {ejemplo}

From `proyecto/codigo/`:

```sh
python3 sin_framework.py
python3 -m unittest discover -s pruebas
```

You will see two conversations: in the first, A-1002 gets cancelled, and in the second it doesn’t. The tests that need LangChain show up as skipped.

## Change one answer

In `guiones.py`, write a new script where the model requests `consultar_pedido` for A-1001, which has already shipped, and then replies without requesting anything else. Run it with `conversacion(your_script, [])` and note how many times the model was called and whether there was a pause. The list holds one `True` or `False` per pause; with an empty list, a pause stops the program without cancelling anything.

## Takeaway {llevarte}

With a fake model, you decide what the model answers. That is how you test that your loop reacts well to each answer.
