---
original: 73a9be9b7e97
---
# Variant

Lucía is paused before cancelling A-1002 and the server restarts. Predict what happens when she answers “yes” in each setup:

1. Agent with `InMemorySaver`; real shop in a database.
2. State saved in `thread-lucia.json`; toy shop `Tienda()` in memory. Before the restart, another conversation had already cancelled A-1002.
3. Persistent checkpointer; real shop. During the restart, the order left the warehouse.

# Transfer

A government forms site keeps the progress of a long form in the server’s memory. It has two servers and each request can land on either.

1. What happens to someone who completed two steps when the third lands on the other server?
2. What changes if the progress is stored in a shared database?
3. Edge case: the person comes back after three months. Should they be able to resume?
