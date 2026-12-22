# Practice · LangChain with a shop agent

One exercise per unit. Each has a **core** part, about 5 minutes on top of the block’s 14 minutes of reading, and an optional **extension**. The eight core parts add up to about 40 minutes; with the 112 minutes of reading, the shortcut takes about 2 h 30 in total. Write your answers before opening [soluciones.en.md](soluciones.en.md).

Everything is fictional: the shop, Lucía, Tomás and the orders. Nothing uses the network, accounts, databases or paid APIs. The code keeps its Spanish names (`consultar_pedido` = look up order, `cancelar_pedido` = cancel order, `preparando` = being prepared, `enviado` = shipped).

**What is simulated and what is real.** The model is always a scripted double: its answers are written in advance in `codigo/guiones.py`. Everything else really runs: the loop, the tools, the in-memory shop, LangChain’s middleware, the LangGraph graph and the callbacks. The tokens in `limites.py` are made up and the price is fictional.

**Before you start: nothing leaves your machine.** If you ever set up LangSmith, your environment may have tracing turned on. Turn it off in the terminal you will work in: `unset LANGSMITH_TRACING_V2 LANGSMITH_TRACING LANGCHAIN_TRACING_V2 LANGCHAIN_TRACING LANGSMITH_API_KEY LANGCHAIN_API_KEY`. Even so, every program in the project first imports `sin_trazas.py`, which sets those four tracing variables to `false` and turns LangSmith off with `langsmith.configure(enabled=False)`, so it sends no traces if you forget.

**How to run.** From `codigo/`:

- With nothing installed (Python 3.11 or newer): `python3 sin_framework.py` and `python3 -m unittest discover -s pruebas`.
- With LangChain (free, no account): `python3 -m venv .venv`, `. .venv/bin/activate`, `pip install -r requirements.txt`. Then `python con_langchain.py` and the rest.
- If you can’t install, each program’s output is in `evidencia/`.

---

## Unit 1 · Decide and read a trace

**Core (5 min, no computer).**

1. For each request, choose plain Python, LangChain, LangGraph or LangSmith, and justify it in one line.
   - A. A button that summarises a product review with one model call.
   - B. The shop assistant, with two tools and confirmation before cancelling.
   - C. A refund with fixed steps: verify, get a supervisor’s approval and pay the money back.
   - D. Knowing how many conversations this week ended with a rejected cancellation.
2. Read the simulated trace in capsule 6 and write down what went right, what went wrong and where you would fix it.

**Review.** Go back to the answer you kept from capsule 1 (“which parts would you need to program?”) and tick the ones that came up in the unit: model, tools, loop, confirmation, saved state, cap.

## Unit 2 · Change the script

**Core (5 min, nothing to install).**

1. Run `python3 sin_framework.py` and the tests. Note how many tests pass and how many are skipped.
2. Write a new script: the model requests `consultar_pedido` for A-1001 and then replies without requesting anything. Run it with `conversacion(your_script, [])`: the list holds one `True` or `False` per pause, and if a pause shows up without a decision the program stops without cancelling.
3. Answer: was there a pause? How many times was the model called?

**Extension.** Write a script where the model asks to cancel A-1003, which is already cancelled, and Lucía confirms. What does the shop return? What should the model say?

## Unit 3 · Read the messages

**Core (5 min, with LangChain installed or looking at `evidencia/`).**

1. Run `python3 sin_framework.py` and `python con_langchain.py`. Each case in `sin_framework.py` prints two blocks: `traza`, the loop steps, and `mensajes`, the list the model receives. `con_langchain.py` prints the pause, the messages, the reply to the customer and the cancellation attempts. Both versions print the reply to the customer (`respuesta a la persona`) before the counters (model calls and cancellation attempts), and build it from the actions and the shop’s state, not from the model’s text.
2. In case 2, put the `mensajes` block from `sin_framework.py` next to the messages from `con_langchain.py` and match them by role. Which `traza` steps have no message?
3. Copy the text of the tool message for the rejection in each version. Who wrote it?

**Extension.** In `con_langchain.py`, print `m.content_blocks` for each model message. Which block types appear when the message carries a tool request?

## Unit 4 · A new tool

**Core (5 min).** Answer in writing, without programming yet:

1. Does `cambiar_direccion(pedido_id, direccion)` (change address) go in `interrupt_on`? With which decisions?
2. Write its description (docstring).
3. What should it return if the order has already shipped?

**Extension (15–20 min).**

1. Add a `cambiar_direccion` method to `Tienda` that rereads the status and only acts if the order is still being prepared.
2. Define the tool with `@tool` inside a copy of `armar_agente`.
3. Write a script where the model looks up A-1002 and asks to change the address.
4. Write a test that checks the address doesn’t change before the decision and that an `edit` saves the corrected address.

## Unit 5 · Two customers at once

**Core (5 min).** Write down the order in which answers will be requested from the scripted double if: Lucía asks to cancel A-1002, Tomás asks to cancel A-1004, both end up paused, and Tomás resumes first (saying “no”) and then Lucía (saying “yes”).

**Extension (15 min).** Program it with a single agent and two `thread_id` values. Add Tomás’s order A-1004 to the shop, being prepared. Check the final statuses and that each thread has its own messages.

## Unit 6 · The order changes during the pause

**Core (5 min).**

1. Run `python con_langgraph.py` and find the line in the code that prevents the cancellation in the fourth case.
2. Open `soluciones/codigo/efecto_antes_de_interrupt.py` without running it. Write down how many cancellation attempts you expect with a “no” and what state the order ends up in. Then run it.

**Extension (10 min).** Add an `avisar` (notify) node to `con_langgraph.py` that builds the final message for Lucía from `resultado`, including when nothing was asked because the order had already shipped.

## Unit 7 · Read your trace

**Core (5 min).**

1. Run `python traza_local.py`. For each line, note which call it happened in and which message it added.
2. Compare with the simulated trace from unit 1: which step from that one doesn’t exist in this one?

**Extension (10 min).** Repeat the trace with the `CONSULTA_Y_NO_CONFIRMA` script and a `reject` decision. Before running it, write down which runs you expect. Does a `cancelar_pedido` run appear?

## Unit 8 · With or without LangChain?

**Core (5 min).** Write your decision in three lines: with or without LangChain, which caps and what is missing for production.

**Extension (20 min): a one-page report.**

1. **With or without LangChain.** Compare `sin_framework.py` and `con_langchain.py`: what you handle by hand in each and which tests both pass.
2. **LangGraph.** Would you write the cancellation as a graph? Which part would you leave to the model?
3. **Caps.** Choose a `run_limit` for the model and for `consultar_pedido`, and justify them.
4. **Cost.** With the fictional price in `limites.py`, estimate 1,000 three-turn conversations like the ones in the example.
5. **For production.** List what is missing: a real model, a persistent checkpointer, evaluations and whether you use LangSmith, and with which data.
6. **Before and after.** Compare with your answer from capsule 1.
