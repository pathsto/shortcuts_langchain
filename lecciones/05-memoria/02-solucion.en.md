---
original: 8cdbc20dfbf5
---
# Variant

1. 2: Lucía’s thread already had “a” and adds “c”. Tomás’s doesn’t count.
2. 1: `"Lucia"` and `"lucia"` are different threads. The `thread_id` is compared as is: a capital letter or an accent makes it another thread.
3. 1: wiping what was saved is like restarting an `InMemorySaver`. The earlier conversation no longer exists.

Case 2 is a real bug: an identifier built from what the person types can split one conversation in two.

# Transfer

| Option | Problem |
|---|---|
| a | Two customers with the same name share a thread and see each other’s messages. It is a data leak |
| b | Every message starts from scratch: the agent remembers nothing and a pause can never be resumed |
| c | A person asking about two orders has two conversations; and someone else’s order number would give access to their thread |
| d | The most reasonable: one thread per conversation, tied to whoever started it |

The rule is the one from the case: the `thread_id` separates conversations, so it has to be unique per conversation and not guessable from someone else’s data.
