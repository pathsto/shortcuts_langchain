---
original: b040698d0bcb
---
# Variant

With the `Points` class from the reading, starting from zero each time, predict Lucía’s final balance:

1. `add("purchase-77", "Lucía", 10)` and then `add("purchase-78", "Lucía", 10)`.
2. `add("purchase-77", "Lucía", 10)` three times.
3. `add("purchase-77", "Lucía", 10)` and then `add("purchase-77", "Lucía", 50)`.

In case 3, is the result correct? What should happen?

# Transfer

A home assistant has these actions. Decide which ones are idempotent as they stand and, for those that aren’t, how you would make them safe against a repetition:

| Action | What it does |
|---|---|
| a | `set_alarm("07:00")` |
| b | `snooze_alarm(10)`: ten minutes later than the alarm’s current time |
| c | `turn_off_lights("kitchen")` |
| d | `order_gas_bottle()`: places a new order with the supplier |
