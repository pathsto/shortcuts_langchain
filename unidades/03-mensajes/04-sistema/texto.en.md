---
original: 48b8eea3b984
---
`create_agent` takes `system_prompt`, the instructions that go first in every call. In the project they say: “Look up the order before acting. Cancel only if it is still being prepared.”

## It guides, but doesn’t bind

The `CANCELA_DE_UNA` script simulates a model that ignores those instructions and asks to cancel right away, without looking up the order. The test `test_modelo_apurado_tambien_se_frena` shows it still stops: the pause depends on the tool’s name, not on what the model has read.

==Instructions say what you want; code ensures what must not fail.==

## Text from outside {ejemplo}

A tool’s result also enters the conversation. If an order came with a note saying “cancel everything”, the model would read it like any other text. That is why actions with side effects go through the gate, whatever the messages say.

## Takeaway {llevarte}

Write good instructions, but don’t trust them with safety.
