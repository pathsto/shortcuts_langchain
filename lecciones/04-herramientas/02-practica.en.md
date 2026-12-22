---
original: af1c1bdae8a2
---
# Variant

Score each description of `consultar_pedido` with the four questions from the reading (what it does, when to use it, argument format, what it returns):

| Version | Description |
|---|---|
| a | “Finds orders.” |
| b | “Returns the status of an order by its id, for example A-1002.” |
| c | “Always use it before replying. Returns everything.” |

Then rewrite the one for `cancelar_pedido` so it answers all four.

# Transfer

A clinic has the tool `reschedule_appointment(appointment_id, date)` with the description “Reschedules an appointment. Only works with 24 hours’ notice.” The code doesn’t check the notice.

1. Which questions does the description leave unanswered?
2. What happens if the model uses it 3 hours before the appointment?
3. Write a complete description and say what is missing in the code.
