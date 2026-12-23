# LangChain with a shop agent

Reading guide · Version 0.1.0 · 22 December 2026 · Shortcut `langchain`, target repo `pathsto/shortcuts_langchain`

Published. No one has reviewed it in full yet; if you find a mistake, let us know.

**The question.** What does LangChain save you when you build an agent that looks up an order and only cancels after confirmation, and what is still up to you?

**Who it is for.** Someone who programs in Python and has never used LangChain. Concepts first, code second.

## How to use this guide

This guide contains eight units of six short capsules. Unit 1 stands on its own and takes about 15 minutes to read. The site expands units 2 through 8 with continuous readings, worked examples, exercises and solutions. The minutes next to each capsule are the ones declared for the short text in this guide. They don’t include those readings or their exercises, which have no measured time yet.

| Block | Topic | What you take away |
|---|---|---|
| 1 | Introduction | What LangChain is, when it helps, the case without a framework and with LangChain, and how it differs from LangGraph and LangSmith |
| 2 | The model | The shared interface, parameters, the fake model and schema-shaped answers |
| 3 | Messages | The four types, the call-result pair and why history grows |
| 4 | Tools | `@tool`, descriptions, errors, side effects and idempotency |
| 5 | State and memory | Checkpointer, `thread_id`, pausing and resuming, and long-term memory |
| 6 | LangGraph | Graphs, `interrupt()` and the rule of the node that starts over |
| 7 | LangSmith | Traces, how to turn it on and a home-made trace without an account |
| 8 | Limits and costs | Tokens, caps, what the framework doesn’t give you and the final decision |

In each capsule: read, answer the question from memory, and only then open the answer. The exercise comes at the end of each block. Instructions and worked solutions are in separate files so you don’t see them too early.

The code keeps its Spanish names: `consultar_pedido` (look up order), `cancelar_pedido` (cancel order), `preparando` (being prepared), `enviado` (shipped), `tienda` (shop).

## What is simulated and what is real

- **Simulated:** the model. It is a fake model (`GenericFakeChatModel` in the LangChain versions, a small class of its own in the framework-free version) that returns answers written in advance. The tokens and price in unit 8 are made up. The trace in the unit 1 exercise is also hand-written.
- **Real, run on 22 December 2026:** the loop, the tools, the in-memory shop, `create_agent`, `HumanInTheLoopMiddleware`, `InMemorySaver`, the LangGraph graph, the caps and the callback trace. The outputs are in `{rel}/proyecto/evidencia/`.
- **Described, not run:** connecting a real model (it needs a provider account and key) and sending traces to LangSmith (it needs an account). What is said about those comes from the official documentation, with links.

## Requirements

- To read: nothing.
- For the framework-free version: Python 3.11 or newer, nothing to install.
- For the LangChain versions: `pip install -r requirements.txt` inside a virtual environment. It is free and needs no account. Pinned versions, tested with Python 3.12.15: langchain 1.7.1, langchain-core 1.9.6 and langgraph 1.3.5.

## Where everything is

- The capsules, in shortcut format: `{rel}/unidades/` (ES and EN).
- The project code and its 29 tests: `{rel}/proyecto/codigo/`.
- The exercises: `{rel}/proyecto/practicas.en.md`. The solutions: `{rel}/proyecto/soluciones.en.md` and `{rel}/proyecto/soluciones/codigo/`.
- The sources, with their licence and what each is for: `{rel}/recursos.json`.

Before you start, write this down on paper: which parts would you need to program so that an assistant looks up an order and only cancels it if the customer confirms? Keep it for the end.
