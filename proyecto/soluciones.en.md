# Worked solutions · LangChain with a shop agent

Open each solution after writing your own. The decision questions have more than one valid answer: what matters is the justification.

The programs in `soluciones/codigo/` are run from that folder. Their output, from 22 December 2026, is in `evidencia/salida-solucion-*.txt`.

---

## Unit 1 · Decide and read a trace

**Decisions.**

- **A. Review summary → plain Python (the provider’s SDK).** It is a single call, with no tools, no loop and no state. LangChain would be one more layer to debug.
- **B. Shop assistant → LangChain.** There is a loop with two tools, a pause with confirmation and per-conversation state: exactly what `create_agent` brings with `HumanInTheLoopMiddleware` and a checkpointer. Plain Python is also defensible if the team prefers not to add the dependency; unit 1 shows it takes under 200 lines.
- **C. Refund with fixed steps → LangGraph.** A model doesn’t need to discover the order: it is written in the graph, with `interrupt()` for the supervisor’s approval.
- **D. Counting rejected cancellations → LangSmith**, or your own logs. It is a question about traces across many conversations, not about how to build the agent.

**Simulated trace.** Right: the gate worked (step 4) and the shop refused to cancel a shipped order (step 6). Wrong: the final reply (step 7) contradicts the result of step 6, and the model offered to cancel a shipped order (step 3). Where to fix it: a test or evaluation that compares the reply with the tool result; a schema-shaped answer (unit 2, capsule 5) so the code can check it; and, optionally, not asking when the order isn’t being prepared (unit 6). The project adds another defence: `veracidad.py` does not read the model’s text: it builds the reply to the customer from the full history of actions (every lookup and every cancellation, matched with its result: each result consumes its pending call and is never reused, and an id repeated within one turn stops everything before anything runs) and from the shop’s current state. With no actions, it presents nothing as fact.

**Review.** The six pieces that came up: model, tools, loop, confirmation in the code, saved state for resuming and a call cap. If the last three were missing from your first answer, that is the most common case: they are the ones you don’t see when the example works.

## Unit 2 · Change the script

- Without LangChain installed: 29 tests, 16 pass and 13 are skipped.
- Script for A-1001 (`soluciones/codigo/guion_a1001.py`): **no pause**, and the model was called **twice**. The loop only stops for `cancelar_pedido`, and this model never requested it.
- Extension: with A-1003, already cancelled, the shop returns `ok: True, motivo: "ya estaba cancelado"` and changes nothing (idempotency). The model should say the order was already cancelled, not that it just cancelled it.

## Unit 3 · Read the messages

Case 2, exactly as the programs print it (`evidencia/salida-sin_framework.txt` and `evidencia/salida-con_langchain.txt`).

`sin_framework.py`, `mensajes` block:

```text
     user: 'Hola, ¿dónde está mi pedido A-1002? Si todavía no salió, cancelalo.'
assistant: '' pide [('consultar_pedido', {'pedido_id': 'A-1002'})]
     tool: '{"pedido_id": "A-1002", "cliente": "Lucía", "estado": "preparando", "producto": "Termo 1 L"}'
assistant: '' pide [('cancelar_pedido', {'pedido_id': 'A-1002'})]
     tool: '{"rechazado": true, "motivo": "La persona no confirmó la cancelación."}'
assistant: 'Entendido, no cancelé nada. Tu pedido A-1002 sigue en preparación.'
```

`con_langchain.py`:

```text
human: 'Hola, ¿dónde está mi pedido A-1002? Si todavía no salió, cancelalo.'
   ai: '' pide [('consultar_pedido', {'pedido_id': 'A-1002'})]
 tool: '{"pedido_id": "A-1002", "cliente": "Lucía", "estado": "preparando", "producto": "Termo 1 L"}'
   ai: '' pide [('cancelar_pedido', {'pedido_id': 'A-1002'})]
 tool: 'User rejected the tool call for `cancelar_pedido` with reason: La persona no confirmó la cancelación.'
   ai: 'Entendido, no cancelé nada. Tu pedido A-1002 sigue en preparación.'
```

- Matching: `user` ↔ `human`, `assistant` ↔ `ai`, `tool` ↔ `tool`. There are six messages in the same order, and five have the same content.
- The `pausa`, `decision` and `respuesta` steps in the `traza` have no message: the model never sees them. For the model, the conversation goes straight from the cancellation request to the result, and the program builds the `respuesta` for the customer after the model’s last message.
- The rejection is the fifth message, and it is the only one that differs. Without a framework, `correr()` writes it: `{"rechazado": true, "motivo": "La persona no confirmó la cancelación."}`. With LangChain, `HumanInTheLoopMiddleware` writes it, with `status="error"`, because the tool never ran: “User rejected the tool call for `cancelar_pedido` with reason: La persona no confirmó la cancelación.”
- Extension: in a message with a tool request, `content_blocks` holds a block of type `tool_call`. In the final reply, one of type `text`.

## Unit 4 · A new tool

Full solution in `soluciones/codigo/cambiar_direccion.py`.

1. **Yes, it goes in `interrupt_on`**, with `approve`, `edit` and `reject`. It changes the order, and a wrong address sends the parcel elsewhere. `edit` lets the customer correct the address before it is applied. `consultar_pedido` still has no pause.
2. A possible description: “Changes the delivery address of an order that is still being prepared. Use it only after looking up the order and when the customer has given the new address. pedido_id: the code, for example A-1002. direccion: street, number and town. Returns ok and, if it failed, the reason.”
3. If the order has shipped: `ok: False` and the reason (“ya está enviado”), without touching anything.

What the run shows: before the decision the address hadn’t changed; with `edit` the corrected address (“Av. Siempreviva 744”) was saved, and the model received a note saying a person replaced the call.

## Unit 5 · Two customers at once

**Script order:** Lucía 1 (look up A-1002), Lucía 2 (cancel A-1002), Tomás 1 (look up A-1004), Tomás 2 (cancel A-1004), Tomás 3 (reply without cancelling), Lucía 3 (reply with the cancellation).

The checkpointer keeps threads apart, but the scripted double is a single iterator: it hands the next answer to whoever asks. That wouldn’t happen with a real model, because each call decides from its own thread’s messages.

Solution in `soluciones/codigo/dos_hilos.py`. Result: A-1002 cancelled, A-1004 still being prepared and six messages in each thread.

## Unit 6 · The order changes during the pause

1. The line that prevents the cancellation is in `Tienda.cancelar`: `if pedido["estado"] != "preparando": return {... "ok": False ...}`. The shop rereads the status when it acts.
2. `efecto_antes_de_interrupt.py`: before anyone answers, the order is **already cancelled**. With a “no”, there are **two** cancellation attempts: one when pausing and one when resuming, because the node runs again from the start. The second returns “ya estaba cancelado” thanks to idempotency, but the confirmation was already pointless.

Extension in `soluciones/codigo/grafo_con_aviso.py`. The `avisar` node has no side effects: it builds the text from `resultado` and, if nothing was asked, from the order’s status. That way the message never contradicts what happened.

## Unit 7 · Read your trace

1. First call: model (2 messages) → `consultar_pedido` → model (4 messages), then the pause. Second call: `cancelar_pedido` → model (6 messages). They are two traces in the same thread.
2. The simulated trace in unit 1 had “pause” and “decision” steps. In the callback trace they don’t appear as model or tool runs: the pause is the gap between the two calls.
3. Extension (`soluciones/codigo/traza_rechazo.py`): **no `cancelar_pedido` run appears**. The tool never ran; the middleware wrote the rejection message without calling it. You see three model calls and one lookup.

## Unit 8 · With or without LangChain?

One possible answer among several valid ones:

- **With LangChain.** It saves me the pause and answering by id, per-thread persistence and switching providers. The tests cover each version separately (29 in total), and the outputs in `evidencia/` show the same sequence of messages in both. By hand, I would have to maintain saving and resuming the state.
- **LangGraph.** Yes for the cancellation: look up → check → confirm → cancel as fixed steps. The model only for understanding the customer’s message.
- **Caps.** `ModelCallLimitMiddleware(run_limit=6)`: the normal case uses 3 calls and leaves room for a clarification. `ToolCallLimitMiddleware(tool_name="consultar_pedido", run_limit=3)`. Both, because the tool cap with `continue` doesn’t end the loop (unit 8, capsule 3).
- **Cost (fictional).** 1,000 × US$0.0063 = **US$6.30**. Longer conversations cost more than proportionally per turn, because every turn carries the history.
- **For production.** A real model with a set of evaluations; a persistent checkpointer; tool error handling (unit 4); checking that the order belongs to the person asking; and deciding whether to use LangSmith, masking personal data.

The opposite decision, without a framework, is also valid if justified: fewer dependencies and full control, in exchange for maintaining persistence and pauses yourself.
