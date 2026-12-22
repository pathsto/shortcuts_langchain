---
original: 43385cdc4919
---
# Variant

Start from the paused `estado` in the reading, before saving it. Predict what happens in each case:

1. `correr(estado, modelo, tienda)`, with no decision.
2. `correr(estado, modelo, tienda, aprobar="si")`.
3. Before saving, someone adds `estado["tienda"] = tienda` and then calls `json.dumps(estado)`.
4. Someone adds `estado["last"] = ("A-1002", 2)`, saves with `json.dumps` and loads with `json.loads`. What type does `last` have when it comes back?

# Transfer

A bike rental app asks for the details across three screens, and the person can close the phone between them. You want to save the progress as JSON.

1. Which fields do you need to resume on the right screen?
2. What happens to each of these values when saved: the start time as a `datetime`, the accessories as a set `{"helmet", "lock"}` and the station as a tuple `(12, 4)`?
3. What wouldn’t you store in that state?
