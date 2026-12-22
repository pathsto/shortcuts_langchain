---
original: 1e44d3862571
---
You will run the graph, change the world during the pause and check the rule about the node that starts over. The full instructions are in `proyecto/practicas.en.md`, unit 6.

## Run it and look {ejemplo}

```sh
python con_langgraph.py
```

Look at the fourth case: the order becomes “enviado” (shipped) while Lucía is deciding. She says “yes” and the result is `ok: False`. Find the line in the code that prevents the cancellation.

## Predict and check

Open `proyecto/soluciones/codigo/efecto_antes_de_interrupt.py` without running it. Write down how many cancellation attempts you expect with a “no” and what state the order will end up in. Then run it and compare.

To finish, add an `avisar` node to `con_langgraph.py` that builds the final message for Lucía from `resultado`.

## Takeaway {llevarte}

A long pause changes the world. The step that acts has to look at it again.
