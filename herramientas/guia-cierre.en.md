## Final review

Answer from memory, then compare with each block’s idea.

1. **Introduction.** LangChain gives you the loop, pauses and persistence; business rules are still yours. LangGraph orchestrates and LangSmith observes.
2. **The model.** It proposes calls and runs nothing. Switching it is one line and a round of tests. A fake model tests your code, not its judgement.
3. **Messages.** The model rereads the whole list on every turn. Every requested call needs its ToolMessage, including rejected ones.
4. **Tools.** The model only sees the name, description and schema. A tool that changes something checks when it acts and is idempotent.
5. **State and memory.** Checkpointer plus `thread_id`. Resuming means invoking the same thread again with the decision.
6. **LangGraph.** Write down the order you already know. On resume, the node starts over: side effects go after the `interrupt()`.
7. **LangSmith.** It records what happened and needs an account. Before switching it on, decide which personal data must not leave.
8. **Limits and costs.** Cost grows with turns. Always cap model calls. Pin versions and test without spending.

Now take out the paper from the start. Which parts did you name? The ones most often forgotten are the confirmation in code, the state for resuming and the cap.

## Appendix · The essential code

For reading without opening the project folder. The full, commented code is in `{rel}/proyecto/codigo/`. Comments are in Spanish.

### The framework-free loop (`sin_framework.py`)

{codigo:proyecto/codigo/sin_framework.py:procesar_llamadas,correr}

### The same agent with LangChain 1.7.1 (`con_langchain.py`)

{codigo:proyecto/codigo/con_langchain.py:armar_agente,decision_para,conversacion}

## Versions and currency

Checked on 22 December 2026 on PyPI and docs.langchain.com: langchain 1.7.1 (21 December 2026), langchain-core 1.9.6, langgraph 1.3.5 and langsmith 0.18.2. The tests ran with deprecation warnings treated as errors, and none appeared. We avoided what the documentation marks as replaced or deprecated: `create_react_agent` (replaced by `create_agent` in 1.0), `langchain-classic` chains and the `transformers` parameter of `create_agent` (deprecated since 1.7). Pauses use `per_call` mode, which the documentation recommends for new agents.

## Licence

Original material under CC BY-SA 4.0. The LangChain documentation cited lives in an MIT-licensed repository; the Anthropic article and the pricing page have no open licence and are only linked.
