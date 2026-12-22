---
original: 951ebc09c110
---
Two short tasks with the shop case. Write your answers before opening the question. The worked solution is in `proyecto/soluciones.en.md`, unit 1.

## Decide {ejemplo}

For each request from a team, choose plain Python, LangChain, LangGraph or LangSmith, and justify it in one line.

- **A.** A button that summarises a product review with one model call.
- **B.** The shop assistant, with two tools and confirmation before cancelling.
- **C.** A refund whose steps must not change order: verify, get a supervisor’s approval and pay the money back.
- **D.** Knowing how many conversations this week ended with a rejected cancellation.

## Read this trace {ejemplo}

This trace is simulated: we wrote it for the exercise.

```text
1 model     requests consultar_pedido("A-1001")
2 tool      consultar_pedido → estado: enviado (shipped)
3 model     requests cancelar_pedido("A-1001")
4 pause     Do you confirm cancelling A-1001?
5 decision  yes
6 tool      cancelar_pedido → ok: false, already shipped
7 model     “Done, your order A-1001 has been cancelled.”
```

What went right, what went wrong, and where would you fix it?

## Takeaway {llevarte}

Choose the tool by the need. In a trace, look for the gap between what happened and what was said.
