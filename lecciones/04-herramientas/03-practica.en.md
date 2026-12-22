---
original: ec734ee0eff6
---
# Variant

For each situation, with no error middleware, decide whether the model receives a normal `ToolMessage`, an error `ToolMessage`, or execution stops with an exception.

1. The model requests `consultar_pedido` with `{"pedido_id": "A1002"}`, without the hyphen, and the shop works.
2. The model requests `consultar_pedido` with `{"pedido": "A-1002"}`.
3. The model requests `consultar_pedido` with `{"pedido_id": "A-1002"}` and the shop raises `ConnectionError`.
4. The model requests `cancelar_pedido` for A-1001, which has already shipped.

# Transfer

An agent sends notices by email with `send_notice(recipient, text)`. For each failure, decide whether the model should see it (to correct itself or tell the person), whether to retry, or whether to stop and alert someone on the team:

| Failure | Description |
|---|---|
| a | The model passed `recipient="lucia"`, with no domain |
| b | The mail server doesn’t respond |
| c | The server accepted the message, but the connection dropped before confirming |
| d | The email bounces because the mailbox doesn’t exist |
