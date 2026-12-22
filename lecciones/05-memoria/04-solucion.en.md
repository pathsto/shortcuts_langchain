---
original: b9533a3dc474
---
# Variant

1. The pause is lost. The “yes” has nothing to answer and Lucía has to start again. The shop keeps its orders, but nothing is cancelled.
2. The state is recovered from the file and the pause resumes, but the new shop has A-1002 being prepared again and the earlier cancellation was lost. It gets cancelled “now” a second time: the agent survived the restart and the shop didn’t.
3. The pause resumes and `Tienda.cancelar` rereads the status: `ok: False` with “ya está enviado” (already shipped).

Case 2 shows that saving the agent’s state isn’t enough: the business data has to live in its own persistent place.

# Transfer

1. That server doesn’t have their progress: the form starts over or fails. It is the same problem as `InMemorySaver` with a restart.
2. Any server can resume, because the state no longer depends on the process. That is the idea of the persistent checkpointer.
3. It depends on the process’s rules, but setting an expiry is wise. And if they resume, whatever may have changed, like requirements or prices, has to be validated again before acting.

The question from the reading works for any system: how long can a pause last and where does it live in the meantime.
