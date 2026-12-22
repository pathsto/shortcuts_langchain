---
original: 2d885653c5a1
---
# Variant

With the `run_turn` function from the reading and `saved` empty at the start, predict what the last call of each sequence returns:

1. `run_turn("lucia", "a")`, `run_turn("tomas", "b")`, `run_turn("lucia", "c")`
2. `run_turn("Lucia", "a")`, `run_turn("lucia", "b")`
3. `run_turn("lucia", "a")`; then `saved = {}` runs; then `run_turn("lucia", "b")`

# Transfer

A business builds its agent’s `thread_id` in four ways. For each one, decide what problem it brings:

| Option | `thread_id` |
|---|---|
| a | The customer’s first name |
| b | A new random value on every message |
| c | The order number |
| d | A session identifier created when the chat opens and stored with the account |
