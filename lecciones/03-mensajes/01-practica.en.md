---
original: eb1655b384a2
---
# Variant

Take the `CANCELA_DE_UNA` script from `guiones.py`: the model asks to cancel A-1002 without looking it up, and Lucía doesn’t confirm (`decisiones=[False]`).

1. Write the list of messages left in the state at the end, with the type and a summary of the content.
2. Count how many messages of each type there are, not counting the system message.
3. How many messages does the model receive in its second call, counting the system message?

# Transfer

A library assistant is helping Sofía. Classify each piece as `SystemMessage`, `HumanMessage`, `AIMessage` or `ToolMessage`:

| Piece | Content |
|---|---|
| a | “You are the library assistant. Renew loans only if there are no holds.” |
| b | “I want to renew The Tunnel.” |
| c | Text “Checking your loan” and a `find_loan` request with `book="The Tunnel"` |
| d | `{"book": "The Tunnel", "holds": 1}` |
| e | A result with `status="error"`: the librarian rejected the renewal |
| f | “I couldn’t renew it: there is a hold.” |

Edge cases: is piece c one message or two? Does piece e stop being a tool message because it is an error?
