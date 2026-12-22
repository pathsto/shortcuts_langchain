---
original: 29fc81a11c38
---
You will read the case’s home-made trace, compare it with the simulated trace from unit 1 and test what happens with a rejection. The full instructions are in `proyecto/practicas.en.md`, unit 7.

## Run it and place each step {ejemplo}

```sh
python traza_local.py
```

For each line of output, note which call it happened in and which message it added to the conversation. Compare with the simulated trace from unit 1: which step from that one doesn’t exist in this one?

## Change the case

Copy the main block of `traza_local.py` and use the `CONSULTA_Y_NO_CONFIRMA` script with a `reject` decision. Before running it, write down which runs you expect to see. Then check whether a `cancelar_pedido` run appears.

## Takeaway {llevarte}

A trace tells you what ran. What was decided not to run shows up in the messages.
